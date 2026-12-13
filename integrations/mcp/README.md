# MCP server

`hz mcp` speaks the Model Context Protocol over stdio. Any MCP client can use it: Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Zed, Gemini CLI, and ChatGPT (developer mode, through a bridge that exposes stdio servers).

The host model does the rewriting, so no API key is needed:

1. `humanizer_instructions` returns the full editing rules for the mode and language.
2. The host model rewrites the text.
3. `humanizer_fact_check` and `humanizer_score` verify the result.

`humanizer_rewrite` is also offered, for clients that want the server to call a model itself; it needs a provider key in the server's `env`.

Replace `/path/to/humanizer-omni` below with where you put this folder. If you installed with pip, use `"command": "hz", "args": ["mcp"]` instead.

## Claude Desktop

Settings → Developer → Edit Config, then add to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "humanizer-omni": {
      "command": "python3",
      "args": ["/path/to/humanizer-omni/scripts/hz.py", "mcp"]
    }
  }
}
```

## Claude Code

```bash
claude mcp add humanizer-omni -- python3 /path/to/humanizer-omni/scripts/hz.py mcp
```

## Cursor (`~/.cursor/mcp.json`) and Windsurf (`~/.codeium/windsurf/mcp_config.json`)

```json
{
  "mcpServers": {
    "humanizer-omni": {"command": "python3", "args": ["/path/to/humanizer-omni/scripts/hz.py", "mcp"]}
  }
}
```

## VS Code (`.vscode/mcp.json`)

```json
{
  "servers": {
    "humanizer-omni": {"type": "stdio", "command": "python3", "args": ["/path/to/humanizer-omni/scripts/hz.py", "mcp"]}
  }
}
```

## Gemini CLI (`~/.gemini/settings.json`)

```json
{
  "mcpServers": {
    "humanizer-omni": {"command": "python3", "args": ["/path/to/humanizer-omni/scripts/hz.py", "mcp"]}
  }
}
```

## Letting the server call a model

Add an `env` block with a key, for example:

```json
"env": {"ANTHROPIC_API_KEY": "sk-ant-...", "HUMANIZER_PROVIDER": "anthropic"}
```
