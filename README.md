# mcprack-sync-claude

Keep **Claude Desktop** (and optionally **Claude Code**) MCP server configuration
up to date from a [mcprack](https://github.com/VitexSoftware/mcprack) catalog.

## Install

```bash
sudo apt install mcprack-sync-claude
# or from source (with mcprack-client on PYTHONPATH / installed):
pip install .
```

## One-time setup

1. In mcprack, create a personal API token (user menu → API tokens).
2. Configure the sync tool:

```bash
mcprack-sync-claude configure \
  --url https://mcprack.example.com \
  --token-file ~/.config/mcprack/token
```

Settings are stored in `~/.config/mcprack/client.env` (shared with the Cursor and VS Code sync tools).

## Sync

```bash
mcprack-sync-claude sync              # Claude Desktop
mcprack-sync-claude sync --dry-run
mcprack-sync-claude sync --claude-code   # merge into ~/.claude.json
mcprack-sync-claude status
```

Default target (Linux): `~/.config/Claude/claude_desktop_config.json`

Only the `mcpServers` key is updated. Other top-level keys (preferences, etc.)
and local-only servers that were never managed by mcprack are preserved.

## Agent Skills

`sync` also writes the skills you selected in mcprack into `~/.claude/skills`.
This applies to `--claude-code` only; Claude Desktop takes skills through its own UI.
A skill directory you made yourself is never overwritten or removed; only the
skills mcprack put there are. Skip skills with `sync --no-skills`.

Scripts inside skills are programs your agent may run, so they are synced only
after `mcprack-sync-claude configure --allow-skill-scripts` on that machine.

## Server groups

Only the mcprack server groups you choose are registered, one entry
`mcprack-<group>` per group (create groups at `<mcprack>/groups`).

```bash
mcprack-sync-claude sync                 # asks which groups, then for confirmation
mcprack-sync-claude sync --group NAME    # no questions; repeatable
```

The choice is remembered. Unattended runs use it and never add a group by
themselves; without a confirmed choice they change nothing. After a sync in a
terminal you are offered the hourly systemd user timer.

## Automatic updates

Enable the systemd user timer:

```bash
systemctl --user enable --now mcprack-sync-claude.timer
```

## License

MIT
