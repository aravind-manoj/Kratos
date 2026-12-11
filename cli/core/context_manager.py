import re
from collections.abc import Mapping

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage

from cli.core.logger import log_info, log_warn


_CONTEXT_LIMIT_ERRORS = (
  re.compile(r"\b(?:model_)?context_(?:length|window)_exceeded\b", re.IGNORECASE),
  re.compile(r"\bmax(?:imum)? context (?:length|window|size)\b", re.IGNORECASE),
  re.compile(
    r"\bcontext (?:length|window|size|limit)(?: limit)? "
    r"(?:(?:is|was|has been) )?(?:exceeded|reached)\b",
    re.IGNORECASE,
  ),
  re.compile(r"\bcontext (?:window )?overflow\b", re.IGNORECASE),
  re.compile(
    r"\bexceed(?:s|ed)? (?:the )?(?:(?:maximum|available) )?"
    r"context (?:length|window|size|limit)\b",
    re.IGNORECASE,
  ),
  re.compile(r"\bprompt (?:is )?too long\b", re.IGNORECASE),
  re.compile(
    r"\bprompt (?:size|length|tokens?)\b.{0,100}"
    r"\b(?:exceed(?:s|ed)?|too large|maximum|limit)\b",
    re.IGNORECASE | re.DOTALL,
  ),
  re.compile(
    r"\binput token count\b.{0,120}\b(?:exceeds? the maximum|"
    r"model only supports up to|exceed(?:s|ed) the limit)\b",
    re.IGNORECASE | re.DOTALL,
  ),
  re.compile(
    r"\b(?:input|prompt|request) token(?: count)?\b.{0,100}"
    r"\b(?:exceed(?:s|ed)?|greater than|above)\b",
    re.IGNORECASE | re.DOTALL,
  ),
  re.compile(
    r"\b(?:input|prompt|context) tokens?\b.{0,100}"
    r"\b(?:exceed(?:s|ed)?|limit|maximum|allowed|supported)\b",
    re.IGNORECASE | re.DOTALL,
  ),
  re.compile(
    r"\b(?:exceed(?:s|ed)?|greater than|above)\b.{0,100}"
    r"\b(?:maximum )?(?:input|prompt) tokens?\b",
    re.IGNORECASE | re.DOTALL,
  ),
  re.compile(r"\btoo many tokens\b", re.IGNORECASE),
)

_ERROR_FIELDS = (
  "message",
  "code",
  "type",
  "data",
  "body",
  "response_body",
  "responseBody",
  "error",
  "response",
  "cause",
  "__cause__",
  "__context__",
  "last_error",
  "lastError",
  "details",
  "errors",
  "reason",
)


class ContextManager:
  """Validate tool history and prune it only after a model context-limit error."""

  CONTENT_TRIM_MARKER = "\n…[context shortened after token limit]…\n"
  MIN_RETAINED_CONTENT = 80

  @classmethod
  def is_context_limit_error(cls, error: object) -> bool:
    """Recognize provider context/input token errors, including wrapped errors."""
    pending = [error]
    seen: set[int] = set()

    while pending:
      value = pending.pop()
      if isinstance(value, str):
        if any(pattern.search(value) for pattern in _CONTEXT_LIMIT_ERRORS):
          return True
        continue
      if value is None or id(value) in seen:
        continue
      seen.add(id(value))

      if isinstance(value, Mapping):
        pending.extend(value.values())
        continue
      if isinstance(value, (list, tuple, set)):
        pending.extend(value)
        continue
      if isinstance(value, BaseException):
        try:
          pending.append(str(value))
        except Exception:
          pass
      for field in _ERROR_FIELDS:
        try:
          nested = getattr(value, field, None)
        except Exception:
          continue
        if nested is not None and not callable(nested):
          pending.append(nested)

    return False

  def normalize_messages(self, messages: list) -> list:
    """Remove orphaned tool results and incomplete tool-call batches.

    A provider expects every assistant tool call to be followed immediately by
    one result for each call. Keep a batch only when the complete set of
    results is present, and place results in the order of the calls.
    """
    systems: list = []
    units: list[list] = []
    index = 0

    while index < len(messages):
      message = messages[index]
      if isinstance(message, SystemMessage):
        systems.append(message)
        index += 1
        continue

      if isinstance(message, AIMessage) and message.tool_calls:
        tool_results: list[ToolMessage] = []
        end = index + 1
        while end < len(messages) and isinstance(messages[end], ToolMessage):
          tool_results.append(messages[end])
          end += 1

        call_ids = [call.get("id") for call in message.tool_calls]
        result_by_id: dict[str, ToolMessage] = {}
        valid_ids = all(isinstance(call_id, str) and call_id for call_id in call_ids)
        unique_ids = valid_ids and len(call_ids) == len(set(call_ids))
        unique_results = True
        for result in tool_results:
          call_id = result.tool_call_id
          if call_id in result_by_id:
            unique_results = False
          result_by_id[call_id] = result

        if (
          valid_ids
          and unique_ids
          and unique_results
          and set(call_ids) == set(result_by_id)
        ):
          units.append([message, *(result_by_id[call_id] for call_id in call_ids)])
        else:
          log_warn(
            "Discarded an incomplete or mismatched tool-call batch from conversation history."
          )
        index = end
        continue

      if isinstance(message, ToolMessage):
        log_warn("Discarded an orphaned tool result from conversation history.")
        index += 1
        continue

      units.append([message])
      index += 1

    # System instructions stay at the front, followed by complete conversation
    # units in their original order.
    return [*systems, *(message for unit in units for message in unit)]

  def trim_context(self, messages: list) -> list | None:
    """Drop old complete turns and shorten old results after a context error.

    Returns ``None`` when the context cannot be reduced without removing the
    latest user input or system instructions. Repeated calls progressively
    shorten retained text, allowing the caller to retry until it fits.
    """
    normalized = self.normalize_messages(messages)
    systems = [message for message in normalized if isinstance(message, SystemMessage)]
    units = self._conversation_units(normalized)
    if not units:
      if self._same_messages(messages, normalized):
        return None
      log_info(f"Repaired malformed tool history: {len(messages)} → {len(normalized)} messages")
      return normalized

    latest_user = next(
      (
        message
        for unit in reversed(units)
        for message in reversed(unit)
        if isinstance(message, HumanMessage)
      ),
      None,
    )
    protected_units = set(range(max(0, len(units) - 2), len(units)))
    if latest_user is not None:
      protected_units.update(
        unit_index
        for unit_index, unit in enumerate(units)
        if any(message is latest_user for message in unit)
      )

    original_size = sum(self._content_size(message) for unit in units for message in unit)
    target_size = max(1, original_size // 2)
    kept_units = list(enumerate(units))
    current_size = original_size

    # Remove the oldest complete user turns first. The latest user message and
    # the two most recent turns remain available to the model.
    for unit_index, unit in list(kept_units):
      if current_size <= target_size:
        break
      if unit_index in protected_units:
        continue
      current_size -= sum(self._content_size(message) for message in unit)
      kept_units = [pair for pair in kept_units if pair[0] != unit_index]

    # If recent tool output alone is still too large, shorten textual message
    # content while retaining every tool call/result ID and batch boundary.
    for _, unit in kept_units:
      for message_index, message in enumerate(unit):
        if message is latest_user or isinstance(message, SystemMessage):
          continue
        if not isinstance(message.content, str):
          continue
        if current_size <= target_size:
          break
        old_size = len(message.content)
        if old_size <= self.MIN_RETAINED_CONTENT:
          continue
        needed_size = max(
          self.MIN_RETAINED_CONTENT,
          min(old_size - 1, old_size - (current_size - target_size)),
        )
        # If a single message accounts for the remaining overflow, halve it
        # so another provider rejection can make further progress.
        if needed_size >= old_size:
          needed_size = max(self.MIN_RETAINED_CONTENT, old_size // 2)
        shortened = self._shorten_text(message.content, needed_size)
        if shortened == message.content:
          continue
        unit[message_index] = message.model_copy(update={"content": shortened})
        current_size += len(shortened) - old_size
      if current_size <= target_size:
        break

    trimmed = [*systems, *(message for _, unit in kept_units for message in unit)]
    if self._same_messages(messages, trimmed):
      return None

    log_info(f"Context trimmed after token-limit error: {len(messages)} → {len(trimmed)} messages")
    return trimmed

  @staticmethod
  def _conversation_units(messages: list) -> list[list]:
    """Group complete conversations by user turn for safe history removal."""
    units: list[list] = []
    current_turn: list = []
    for message in messages:
      if isinstance(message, SystemMessage):
        continue
      if isinstance(message, HumanMessage) and current_turn:
        units.append(current_turn)
        current_turn = []
      current_turn.append(message)
    if current_turn:
      units.append(current_turn)
    return units

  @staticmethod
  def _content_size(message) -> int:
    content = getattr(message, "content", "")
    return len(content) if isinstance(content, str) else len(repr(content))

  @classmethod
  def _shorten_text(cls, content: str, target_size: int) -> str:
    if target_size >= len(content):
      return content
    marker = cls.CONTENT_TRIM_MARKER
    available = max(0, target_size - len(marker))
    head_size = available // 3
    tail_size = available - head_size
    head = content[:head_size] if head_size else ""
    tail = content[-tail_size:] if tail_size else ""
    shortened = f"{head}{marker}{tail}"
    return shortened if len(shortened) < len(content) else content[:target_size]

  @staticmethod
  def _same_messages(first: list, second: list) -> bool:
    return len(first) == len(second) and all(left is right for left, right in zip(first, second))
