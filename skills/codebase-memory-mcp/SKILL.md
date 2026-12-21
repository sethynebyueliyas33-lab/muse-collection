# Codebase Memory MCP

## What it is

Local code knowledge graph (MCP server, pure C, 17 tools). Index a repository once, then ask the graph instead of re-reading whole files: symbols, call paths, file outlines, callers and callees. No account, no API key, no network. Binary at `~/.local/bin/codebase-memory-mcp` (0.12.1).

## When to use it

- Taking over a large or unfamiliar codebase and needing to find where a feature lives.
- Tracing what a change touches before editing.
- Answering "who calls this" without grepping the whole project.
- Cutting token use on big repos by querying the graph instead of reading files.

## How to use it

- Read the connector doc first: `~/workspace/custom-connectors/custom.codebase-memory-mcp/CONNECTOR.md`.
- Index the repo (async, then poll), then call `search_graph`, `search_code`, `trace_path` or `get_file_outline` through the helper `~/workspace/custom-connectors/custom.codebase-memory-mcp/bin/cbm_mcp.py`.
- Never index the home directory itself; the server refuses it. Index a project directory.
- Keep the permanent daemon running (`codebase-memory-mcp daemon start`) so queries stay fast.

## Verified

- 2026-12-08: installed 0.12.1 from the official release (sha256 verified). Indexed `~/workspace/custom-skills/x-cli` in 2 seconds. `search_code` for "tweet" returned 49 matches in 50ms. `search_graph` for "post tweet" returned 11 ranked nodes. MCP `list-tools` returned all 17 tools and `call-tool search_code` returned the same 49 matches through the helper.

## Available connectors

- [Codebase Memory MCP](~/workspace/custom-connectors/custom.codebase-memory-mcp/CONNECTOR.md)
