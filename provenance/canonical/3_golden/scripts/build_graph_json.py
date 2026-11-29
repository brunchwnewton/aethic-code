# Assemble data/graph.json from graph_data.py (the record), sources_data.py (his dated writing before it) and his glossary
# (data/glossary/term_history.json, through glossary_map.py). usage: python3 scripts/build_graph_json.py
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import graph_data as G
import sources_data as S
from glossary_map import MAP, OPT_FAMILY, HIST_FAMILY
H = json.load(open(os.path.join(ROOT, "data", "glossary", "term_history.json"), encoding="utf-8"))
first = {k.split(" :: ", 1)[1]: v for k, v in H["first"].items()}
gl = {}                                       # structure -> [(date as a decimal year, glossary entry, relation)], for Figure 2
for name, targets in MAP.items():
    for s_, rel in targets:
        gl.setdefault(s_, []).append((S.dy(first[name][:10]), name, rel))
for name in OPT_FAMILY + HIST_FAMILY:
    gl.setdefault("nex", []).append((S.dy(first[name][:10]), name, "face"))
nodes = []
for n in G.N:
    n = dict(n)
    n["held_record"] = n["held"]            # what the record alone shows
    w, how, cite = S.HELD[n["id"]]
    n["held"] = (w, how, cite)
    n["pre"] = sorted(S.PRE.get(n["id"], []))
    n["glossary"] = sorted(gl.get(n["id"], []))
    nodes.append(n)
out = {"strands": G.STRANDS, "nodes": nodes, "margin": G.MARGIN, "sources": S.SOURCES, "sb_span": S.SB_SPAN,
       "edges": [dict(zip(("from", "to", "kind", "entries", "label"), e)) for e in G.E],
       "lanes": G.LANES, "arcs": G.ARCS}
assert sorted(G.LANES) == sorted(n["id"] for n in nodes) and set(S.HELD) == {n["id"] for n in nodes}
json.dump(out, open(os.path.join(ROOT, "data", "graph.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(nodes), "nodes;", sum(len(n["faces"]) for n in nodes), "record faces;", sum(len(n["pre"]) for n in nodes), "earlier faces;",
      sum(len(n["glossary"]) for n in nodes), "glossary marks;", len(G.E), "edges")
