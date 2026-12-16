"""CLI for graph-pagerank."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import hits, pagerank


def build_parser():
    p = argparse.ArgumentParser(
        prog="graph-pagerank", description="PageRank and HITS on a link graph."
    )
    p.add_argument("graph", nargs="?", type=Path, default=None)
    p.add_argument(
        "--personalize", default=None, help="node id to teleport to (personalized PageRank)"
    )
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.graph:
            data = json.loads(args.graph.read_text(encoding="utf-8"))
            nodes, edges = data.get("nodes", []), data.get("edges", [])
        else:
            nodes = ["a", "b", "c"]
            edges = [["a", "b"], ["b", "c"], ["c", "a"], ["a", "c"]]
        personalization = {args.personalize: 1.0} if args.personalize else None
        result = {
            "pagerank": pagerank(nodes, edges, personalization=personalization),
            "hits": hits(nodes, edges),
        }
        print(json.dumps(result, indent=2) if args.json else f"pagerank={result['pagerank']}")
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
