# graph-pagerank

Personalized PageRank and HITS hub/authority scoring for citation and link graphs. Built with Python for graph algorithms, solvers, and knowledge graphs, it is designed to run locally and be exercised entirely offline in tests.

## Problem

Link importance needs dangling-node handling and teleport control. This scorer implements power iteration with L1 convergence for both PageRank and HITS.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Demo scores:

```bash
graph-pagerank --json
```

3. Personalized to a seed node:

```bash
graph-pagerank --personalize a --json
```

## Architecture

PageRank redistributes dangling mass per the teleport vector; personalization replaces the uniform teleport distribution. HITS alternately updates authorities/hubs with L2 normalization until stable.

## Usage

```python
from graph_pagerank import pagerank

print(pagerank(["a", "b"], [["a", "b"]]))
```

CLI flags: optional positional `graph`, `--personalize NODE`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
