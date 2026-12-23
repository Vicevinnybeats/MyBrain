---
inclusion: always
---

mybrain: A knowledge graph of this project lives in `mybrain-out/`. For codebase, architecture, or dependency questions, when `mybrain-out/graph.json` exists, use the graph first. For a precise structural lookup, run a terse `file:line` command — `mybrain def NAME`, `mybrain callers NAME` / `mybrain callees NAME` (add `--depth 3` for callers of callers), `mybrain chain FROM TO`, `mybrain importers FILE`, `mybrain tests NAME`, or `mybrain outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. For a broad question about how a feature spans files, run `mybrain query "<question>"` (or `mybrain path "<A>" "<B>"` / `mybrain explain "<concept>"`). These return a scoped subgraph, usually much smaller than `GRAPH_REPORT.md` or raw grep output. Read `GRAPH_REPORT.md` only for broad architecture review or when those commands do not surface enough context.
