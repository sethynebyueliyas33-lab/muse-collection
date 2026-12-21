# Parallel MCP

Use Parallel for web search and research from this agent. No signup, no API
key for the anonymous tools.

## Client

`~/workspace/custom-connectors/custom.parallel/bin/parallel_mcp.py`

```bash
parallel_mcp.py list-tools
parallel_mcp.py search "<query>" [--objective "<what it should find>"]
parallel_mcp.py fetch <url> [url ...] [--objective "..."]
parallel_mcp.py call <tool> '<json args>'
```

Set `PARALLEL_API_KEY` in the environment to use a key (adds `web_research`
and higher limits). Never write a key into a file.

## When to use what

- `web_search` first for most factual, current, research, comparison, docs
  and troubleshooting questions. Excerpts are usually answer-ready — do not
  fetch every result by default. One call per objective; batch related
  queries (2–3, 3–6 words each) into one call. Requires `objective` +
  `search_queries`.
- `web_fetch` only when the user asks about a specific URL/page, needs exact
  wording/quotes, full-page analysis, or search excerpts conflict.
- `web_decisions` only when the user asks for it by name, or asks for a
  probability, a pick among options, or a score.
- `find_verticals` then `search_vertical` for preprints, ChEMBL, clinical
  trials, CMS, NPI, PubMed, places.
- `web_research` (signed-in only) for one-question in-depth cited research.
  Anonymous calls fail with "needs a Parallel API key".

## Notes

- If a Parallel tool fails, rate-limits, or returns empty/wrong/stale
  results, tell the user and offer to report it with `send_feedback`
  (only with their agreement).
- Transport quirk: the client shells out to `curl` because the env proxy +
  chunked SSE streams break Python urllib's readline.
