"""Personalized PageRank and HITS scoring for link graphs."""

from __future__ import annotations


def _adjacency(nodes, edges):
    adjacency = {str(n): [] for n in nodes or []}
    for edge in edges or []:
        src, dst = str(edge[0]), str(edge[1])
        adjacency.setdefault(src, [])
        adjacency.setdefault(dst, [])
        adjacency[src].append(dst)
    return adjacency


def pagerank(nodes, edges, damping=0.85, personalization=None, max_iter=100, tol=1e-10):
    adjacency = _adjacency(nodes, edges)
    keys = sorted(adjacency)
    if not keys:
        return {}
    n = len(keys)
    teleport = {k: 1.0 / n for k in keys}
    if personalization:
        total = sum(float(personalization.get(k, 0)) for k in keys)
        if total > 0:
            teleport = {k: float(personalization.get(k, 0)) / total for k in keys}
    ranks = dict(teleport)
    outgoing = {k: len(adjacency[k]) for k in keys}
    for _ in range(max_iter):
        dangling = sum(ranks[k] for k in keys if outgoing[k] == 0)
        updated = {}
        for node in keys:
            incoming = 0.0
            for src in keys:
                if node in adjacency[src]:
                    incoming += ranks[src] / outgoing[src]
            updated[node] = (1 - damping) * teleport[node] + damping * (
                incoming + dangling * teleport[node]
            )
        delta = sum(abs(updated[k] - ranks[k]) for k in keys)
        ranks = updated
        if delta < tol:
            break
    return {k: round(v, 10) for k, v in ranks.items()}


def hits(nodes, edges, max_iter=100, tol=1e-10):
    adjacency = _adjacency(nodes, edges)
    keys = sorted(adjacency)
    if not keys:
        return {"hubs": {}, "authorities": {}}
    auth = {k: 1.0 for k in keys}
    hub = {k: 1.0 for k in keys}
    for _ in range(max_iter):
        new_auth, new_hub = {}, {}
        for node in keys:
            new_auth[node] = sum(hub[src] for src in keys if node in adjacency[src])
        for node in keys:
            new_hub[node] = sum(new_auth[dst] for dst in adjacency[node])
        norm_a = sum(v * v for v in new_auth.values()) ** 0.5 or 1.0
        norm_h = sum(v * v for v in new_hub.values()) ** 0.5 or 1.0
        new_auth = {k: v / norm_a for k, v in new_auth.items()}
        new_hub = {k: v / norm_h for k, v in new_hub.items()}
        delta = sum(abs(new_auth[k] - auth[k]) for k in keys)
        auth, hub = new_auth, new_hub
        if delta < tol:
            break
    return {
        "hubs": {k: round(v, 10) for k, v in hub.items()},
        "authorities": {k: round(v, 10) for k, v in auth.items()},
    }
