## mybrain

For any question about this repo's architecture, structure, components, or how to add/modify/find
code, use the graph first. For a precise structural lookup, run a terse `file:line` command — `mybrain def NAME`, `mybrain callers NAME` / `mybrain callees NAME` (add `--depth 3` for callers of callers), `mybrain chain FROM TO`, `mybrain importers FILE`, `mybrain tests NAME`, or `mybrain outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. For a broad question about how a feature spans files, run `mybrain query "<question>"` when `mybrain-out/graph.json`
exists. Use `mybrain path "<A>" "<B>"` for relationship questions and `mybrain explain "<concept>"`
for focused-concept questions. These return a scoped subgraph, usually much smaller than the full
report or raw grep output.

Triggers: "how do I…", "where is…", "what does … do", "add/modify a <component>",
"explain the architecture", or anything that depends on how files or classes relate.

If `mybrain-out/wiki/index.md` exists, use it for broad navigation. Read `mybrain-out/GRAPH_REPORT.md`
only for broad architecture review or when query/path/explain do not surface enough context. Only read
source files when (a) modifying/debugging specific code, (b) the graph lacks the needed detail, or
(c) the graph is missing or stale.

Type `/mybrain` in Copilot Chat to build or update the graph.
