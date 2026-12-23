When `mybrain-out/graph.json` already exists and the user asks a question about the corpus, answer from the graph rather than rebuilding it:

```bash
mybrain query "<question>"
```

For a precise structural lookup, use the terse commands — each prints a few `file:line` lines (tens of tokens), like rg:
- `mybrain def NAME` — where NAME is defined (`Class.method` or `FILE:NAME` picks one of several)
- `mybrain callers NAME` / `mybrain callees NAME` — call sites into / out of NAME
- `mybrain callers NAME --depth 3` — callers of callers, indented per hop ("what reaches X", "what breaks if X changes")
- `mybrain chain FROM TO` — the call path from FROM down to TO, one hop per line with file:line
- `mybrain importers FILE_OR_MODULE` — files that import it
- `mybrain tests NAME` — test files that exercise NAME
- `mybrain outline FILE` — a file's symbols with line numbers, instead of reading the whole file

`callers` already runs an rg cross-check for every name it prints: it ends with "rg agrees" or lists the call lines the graph has no edge for, so do not grep again to confirm. Use rg for literal strings, config values and comments.
Use `mybrain query "<question>"` for broad questions about how a feature spans many files; it returns a scoped subgraph. Then read only the lines these commands point to.

Before traversal, expand the question against the graph's own vocabulary so a wording mismatch does not collapse the answer to noise. If the `mybrain query` CLI is unavailable, fall back to an inline NetworkX traversal of `mybrain-out/graph.json`. Answer using only what the graph output contains, and quote `source_location` when citing a specific fact. For that vocab-expansion step, the BFS/DFS traversal modes, the `--budget` cap, the NetworkX fallback, `save-result` feedback, and the `/mybrain path` and `/mybrain explain` flows, see `references/query.md`.
