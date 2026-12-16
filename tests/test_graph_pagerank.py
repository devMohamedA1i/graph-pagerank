import json

from graph_pagerank import hits, pagerank
from graph_pagerank.cli import main

NODES = ["a", "b", "c"]
EDGES = [["a", "b"], ["b", "c"], ["c", "a"], ["a", "c"]]


def test_pagerank_sums_and_order():
    ranks = pagerank(NODES, EDGES)
    assert abs(sum(ranks.values()) - 1.0) < 1e-9
    assert ranks["c"] > ranks["a"]


def test_personalized_and_hits():
    ranks = pagerank(NODES, EDGES, personalization={"a": 1.0})
    assert ranks["a"] == max(ranks.values())
    scored = hits(NODES, EDGES)
    assert scored["authorities"]["c"] >= scored["authorities"]["b"]
    assert scored["hubs"]["a"] >= scored["hubs"]["b"]


def test_cli(capsys):
    assert main(["--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert "pagerank" in payload
