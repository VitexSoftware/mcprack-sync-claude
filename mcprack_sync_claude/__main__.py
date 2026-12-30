from __future__ import annotations

import sys

from mcprack_client.cli import run_cli

from .paths import claude_code_config_path, claude_code_skills_dir, claude_desktop_config_path


def main(argv: list[str] | None = None) -> int:
    argv_list = list(sys.argv[1:] if argv is None else argv)
    use_code = False
    filtered: list[str] = []
    for arg in argv_list:
        if arg in ("--claude-code", "--code"):
            use_code = True
            continue
        filtered.append(arg)

    resolve = claude_code_config_path if use_code else claude_desktop_config_path
    return run_cli(
        prog="mcprack-sync-claude",
        description=(
            "Keep Claude Desktop MCP config in sync with mcprack. "
            "Pass --claude-code to target ~/.claude.json and Agent Skills in ~/.claude/skills instead."
        ),
        tool="claude-code" if use_code else "claude-desktop",
        api_client="claude",
        servers_key="mcpServers",
        resolve_config_path=resolve,
        argv=filtered,
        # Claude Desktop takes skills through its own UI only.
        resolve_skills_dir=claude_code_skills_dir if use_code else None,
        timer_args=("--claude-code",) if use_code else (),
    )


if __name__ == "__main__":
    raise SystemExit(main())
