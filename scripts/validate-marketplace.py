import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SEMVER = re.compile(
    r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"
    r"(?:-(?:0|[1-9][0-9]*|[0-9]*[A-Za-z-][0-9A-Za-z-]*)"
    r"(?:\.(?:0|[1-9][0-9]*|[0-9]*[A-Za-z-][0-9A-Za-z-]*))*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
)
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---(?:\n|$)", re.S)
SKILL_FIELDS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
    "argument-hint",
    "disable-model-invocation",
}


def check(condition, location, message):
    if not condition:
        raise ValueError(f"{location}: {message}")


def valid_name(value):
    return isinstance(value, str) and len(value) <= 64 and NAME.fullmatch(value)


def nonempty_string(value, limit=None):
    return isinstance(value, str) and value.strip() and (limit is None or len(value) <= limit)


def read_json(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"{path}: {error}") from error
    check(isinstance(data, dict), path, "expected a JSON object")
    return data


def read_yaml(raw, path):
    try:
        data = yaml.safe_load(raw)
    except yaml.YAMLError as error:
        raise ValueError(f"{path}: {error}") from error
    check(isinstance(data, dict), path, "expected a YAML mapping")
    return data


def index_catalog(path, codex=False):
    data = read_json(path)
    check(valid_name(data.get("name")), path, "invalid marketplace name")
    if not codex:
        owner = data.get("owner")
        check(isinstance(owner, dict) and nonempty_string(owner.get("name")), path, "missing owner.name")
    entries = data.get("plugins")
    check(isinstance(entries, list) and entries, path, "expected a non-empty plugins array")

    indexed = {}
    for entry in entries:
        check(isinstance(entry, dict), path, "expected a plugin object")
        name = entry.get("name")
        check(valid_name(name) and name not in indexed, path, f"invalid or duplicate plugin name: {name!r}")
        source_path = f"./plugins/{name}"
        if codex:
            check(entry.get("source") == {"source": "local", "path": source_path}, path, f"invalid source for {name}")
            policy = entry.get("policy")
            check(isinstance(policy, dict), path, f"missing policy for {name}")
            check(policy.get("installation") in ("AVAILABLE", "INSTALLED_BY_DEFAULT", "NOT_AVAILABLE"),
                  path, f"invalid installation policy for {name}")
            check(policy.get("authentication") in ("ON_INSTALL", "ON_USE"), path, f"invalid authentication policy for {name}")
            check(nonempty_string(entry.get("category")), path, f"missing category for {name}")
        else:
            check(entry.get("source") == source_path, path, f"invalid source for {name}")
        indexed[name] = entry

    return data["name"], indexed


def validate_skill(skill, plugin):
    path = skill / "SKILL.md"
    raw = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(raw)
    check(match, path, "missing YAML frontmatter")
    meta = read_yaml(match[1], path)
    check(meta.keys() <= SKILL_FIELDS, path, f"unknown frontmatter fields: {meta.keys() - SKILL_FIELDS}")
    check(valid_name(meta.get("name")) and meta["name"] == skill.name, path, "name must match its directory")
    check(nonempty_string(meta.get("description"), 1024), path, "expected a description of 1–1024 characters")
    if "compatibility" in meta:
        check(nonempty_string(meta["compatibility"], 500), path, "invalid compatibility text")

    manual = meta.get("disable-model-invocation", False)
    check(type(manual) is bool, path, "disable-model-invocation must be a boolean")
    if "argument-hint" in meta:
        check(nonempty_string(meta["argument-hint"]), path, "argument-hint must be a string")

    agent_path = skill / "agents/openai.yaml"
    implicit = True
    if agent_path.is_file():
        agent = read_yaml(agent_path.read_text(encoding="utf-8"), agent_path)
        policy = agent.get("policy", {})
        check(isinstance(policy, dict), agent_path, "policy must be a mapping")
        implicit = policy.get("allow_implicit_invocation", True)
        check(type(implicit) is bool, agent_path, "allow_implicit_invocation must be a boolean")
    check(implicit != manual, path, "Codex and Claude Code invocation policies must agree")

    for link in re.findall(r"\]\(([^)\s]+)\)", raw[match.end():]):
        url = urlsplit(link)
        if url.scheme or url.netloc or not url.path:
            continue
        target = (skill / unquote(url.path)).resolve()
        check(target.is_relative_to(plugin) and target.exists(), path, f"unresolved packaged link: {link}")
    return skill.name


def validate_plugin(plugin, codex_entry, claude_entry):
    for path in plugin.rglob("*"):
        check(not path.is_symlink() and not path.is_junction(), path, "store the resource in the package")

    codex = read_json(plugin / ".codex-plugin/plugin.json")
    claude = read_json(plugin / ".claude-plugin/plugin.json")
    check(codex.get("name") == claude.get("name") == plugin.name, plugin, "manifest names must match the plugin")
    version = codex.get("version")
    check(isinstance(version, str) and SEMVER.fullmatch(version) and version == claude.get("version"),
          plugin, "manifests need the same semantic version")
    description = codex.get("description")
    check(nonempty_string(description) and description == claude.get("description") == claude_entry.get("description"),
          plugin, "plugin descriptions must agree")
    check(codex.get("skills") == "./skills/", plugin, "Codex must point to the shared skills directory")
    interface = codex.get("interface")
    check(isinstance(interface, dict) and nonempty_string(interface.get("displayName"))
          and interface.get("category") == codex_entry["category"], plugin, "incomplete Codex interface metadata")

    skills = sorted((plugin / "skills").iterdir())
    check(skills and all(skill.is_dir() for skill in skills), plugin, "expected individual skill directories")
    return [validate_skill(skill, plugin) for skill in skills]


def main():
    codex_name, codex = index_catalog(ROOT / ".agents/plugins/marketplace.json", codex=True)
    claude_name, claude = index_catalog(ROOT / ".claude-plugin/marketplace.json")
    plugins = {path.name: path for path in (ROOT / "plugins").iterdir() if path.is_dir()}
    check(codex_name == claude_name, ROOT, "marketplace names must match")
    check(codex.keys() == claude.keys() == plugins.keys(), ROOT, "catalogs must expose the same plugin directories")

    seen = set()
    for name in sorted(plugins):
        plugin = plugins[name]
        check(not plugin.is_symlink() and not plugin.is_junction(), plugin, "expected a real plugin directory")
        skills = validate_plugin(plugin, codex[name], claude[name])
        for skill in skills:
            check(skill not in seen, plugin, f"duplicate skill name: {skill}")
            seen.add(skill)

    print(f"{codex_name}: {len(plugins)} plugins, {len(seen)} skills validated")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
