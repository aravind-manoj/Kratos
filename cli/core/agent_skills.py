"""Load one task-specific skill and render a specialist's system prompt."""

import re
from pathlib import Path

from jinja2 import Environment, StrictUndefined


SKILL_ROOT = Path(__file__).resolve().parents[1] / "skills"
PROMPT_TEMPLATE = (
  Path(__file__).resolve().parents[1] / "agents" / "prompts" / "sub_agent.jinja"
)
BASELINE_SKILL = "kratos/testing_methodology"
INTERNAL_SKILLS = {BASELINE_SKILL}
_FRONTMATTER = re.compile(r"\A---\s*\n(?P<metadata>.*?)\n---\s*\n", re.DOTALL)
_PROMPT_ENV = Environment(
  autoescape=False,
  undefined=StrictUndefined,
  trim_blocks=True,
  lstrip_blocks=True,
  keep_trailing_newline=True,
)


def _parse_skill_file(skill_path: Path) -> tuple[dict[str, str], str]:
  content = skill_path.read_text(encoding="utf-8")
  frontmatter = _FRONTMATTER.match(content)
  if frontmatter is None:
    return {}, content.lstrip()

  metadata: dict[str, str] = {}
  for line in frontmatter.group("metadata").splitlines():
    key, separator, value = line.partition(":")
    if separator:
      metadata[key.strip()] = value.strip().strip("\"'")
  return metadata, content[frontmatter.end() :].lstrip()


def _qualified_skill_name(skill_path: Path) -> str:
  relative = skill_path.relative_to(SKILL_ROOT)
  return f"{relative.parent.as_posix()}/{relative.stem}"


def _find_skill_file(name: str) -> Path | None:
  root = SKILL_ROOT.resolve()
  if "/" in name:
    candidate = (SKILL_ROOT / f"{name}.md").resolve()
    return candidate if candidate.is_relative_to(root) and candidate.is_file() else None

  candidates = [
    path
    for path in SKILL_ROOT.rglob(f"{name}.md")
    if path.name != "README.md"
    and path.parent.name not in {"__pycache__"}
    and path.resolve().is_relative_to(root)
  ]
  return candidates[0] if len(candidates) == 1 else None


def available_skills() -> list[dict[str, str]]:
  """Return user-selectable skills as category/name and a short description."""
  skills: list[dict[str, str]] = []
  for skill_path in sorted(SKILL_ROOT.rglob("*.md")):
    if skill_path.name == "README.md":
      continue
    if not skill_path.resolve().is_relative_to(SKILL_ROOT.resolve()):
      continue
    if _qualified_skill_name(skill_path) in INTERNAL_SKILLS:
      continue
    metadata, _ = _parse_skill_file(skill_path)
    skills.append(
      {
        "name": _qualified_skill_name(skill_path),
        "description": " ".join(metadata.get("description", "").split()),
      }
    )
  return skills


def skill_catalog_text() -> str:
  skills = available_skills()
  if not skills:
    return "No specialist skills are installed."
  lines = [
    "Available task skills (pass exactly one category/name value to create_skill_subagent):",
    "Each specialist receives the baseline methodology and only its assigned task skill.",
    "Create separate specialists for distinct skills or independent jobs.",
  ]
  lines.extend(f"- {skill['name']}: {skill['description']}" for skill in skills)
  return "\n".join(lines)


def _load_skill(name: str) -> tuple[str, dict[str, str], str]:
  skill_path = _find_skill_file(name)
  if skill_path is None:
    raise ValueError(
      f"Unknown or ambiguous skill '{name}'. Use category/name from list_agent_skills."
    )

  metadata, body = _parse_skill_file(skill_path)
  return _qualified_skill_name(skill_path), metadata, body


def render_subagent_prompt(
  primary_skill: str,
) -> tuple[str, list[str]]:
  qualified_task_skill, metadata, task_content = _load_skill(primary_skill)
  if qualified_task_skill == BASELINE_SKILL:
    raise ValueError("Choose a task skill; the baseline methodology is loaded automatically.")
  qualified_baseline, _, baseline_content = _load_skill(BASELINE_SKILL)
  loaded = [
    {"name": qualified_baseline, "content": baseline_content},
    {"name": qualified_task_skill, "content": task_content},
  ]
  skill_label = metadata.get("name") or qualified_task_skill.rsplit("/", 1)[-1]
  skill_title = " ".join(
    part.capitalize() for part in re.split(r"[-_/]+", skill_label) if part
  )
  template = PROMPT_TEMPLATE.read_text(encoding="utf-8")
  prompt = _PROMPT_ENV.from_string(template).render(
    skill_name=qualified_task_skill,
    skill_title=skill_title,
    skill_description=metadata.get("description", ""),
    loaded_skills=loaded,
  )
  return prompt.strip(), [skill["name"] for skill in loaded]
