import threading
from dataclasses import dataclass
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from cli.core.context_manager import ContextManager
from cli.core.logger import log_info, log_error

@dataclass
class TurnResult:
  stopped: bool = False

class ReactLoop:
  MAX_TOOL_ROUNDS = 20

  def __init__(self, llm, tools: list, system_prompt: str, agent_id: str = "agent"):
    self.llm = llm.bind_tools(tools)
    self.tools_by_name = {t.name: t for t in tools}
    self.messages = [SystemMessage(content=system_prompt)]
    self.context_manager = ContextManager()
    self.agent_id = agent_id

  def run_turn(
    self,
    nudge: str | None = None,
    stop_event: threading.Event | None = None,
  ) -> TurnResult:
    if nudge:
      self.messages.append(HumanMessage(content=nudge))

    for round_num in range(self.MAX_TOOL_ROUNDS):
      if stop_event and stop_event.is_set():
        return TurnResult(stopped=True)

      self.messages = self.context_manager.normalize_messages(self.messages)
      log_info(f"LLM inference (round {round_num + 1})", agent_id=self.agent_id)
      while True:
        try:
          response = self.llm.invoke(self.messages)
          break
        except Exception as error:
          if not self.context_manager.is_context_limit_error(error):
            raise
          trimmed = self.context_manager.trim_context(self.messages)
          if trimmed is None:
            log_error(
              "The model rejected the context size, and no more history can be safely trimmed.",
              agent_id=self.agent_id,
            )
            raise
          self.messages = trimmed

      if response.tool_calls:
        call_ids = [call.get("id") for call in response.tool_calls]
        if (
          any(not isinstance(call_id, str) or not call_id for call_id in call_ids)
          or len(call_ids) != len(set(call_ids))
        ):
          raise RuntimeError("The model returned a tool-call batch with missing or duplicate IDs.")

      print("response: ", response.content)
      self.messages.append(response)

      if not response.tool_calls:
        break

      interrupted = False
      for call_index, tc in enumerate(response.tool_calls):
        if stop_event and stop_event.is_set():
          interrupted = True
          self._append_skipped_tool_results(response.tool_calls[call_index:])
          break

        name = tc.get("name") or "unknown"
        args = tc.get("args") or {}
        call_id = tc.get("id")
        tool = self.tools_by_name.get(name)
        log_info(f"Tool: {name}({args})", agent_id=self.agent_id)

        try:
          result = tool.invoke(args) if tool else f"Unknown tool: {name}"
        except InterruptedError as error:
          self.messages.append(
            ToolMessage(
              content=f"Tool execution interrupted; its outcome may be incomplete: {error}",
              tool_call_id=call_id,
              name=name,
            )
          )
          self._append_skipped_tool_results(response.tool_calls[call_index + 1 :])
          raise
        except Exception as e:
          log_error(f"Tool {name} failed: {e}", agent_id=self.agent_id)
          result = f"Tool error: {e}"

        self.messages.append(
          ToolMessage(content=str(result), tool_call_id=call_id, name=name)
        )

      if interrupted:
        return TurnResult(stopped=True)

    return TurnResult()

  def _append_skipped_tool_results(self, tool_calls: list[dict]) -> None:
    """Close an assistant tool-call batch when execution stops partway through."""
    for tool_call in tool_calls:
      call_id = tool_call.get("id")
      if not call_id:
        continue
      self.messages.append(
        ToolMessage(
          content="Tool was not executed because the agent stopped before reaching it.",
          tool_call_id=call_id,
          name=tool_call.get("name") or "unknown",
        )
      )
