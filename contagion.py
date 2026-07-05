"""
Simple vs Complex Contagion on a Social Network
================================================

This project simulates how information or behavior spreads through a social
network under two competing mechanisms:

  1) SIMPLE contagion  : a node becomes active if *any* one of its active
                         neighbors transmits to it (with probability p per
                         active neighbor). Analogous to disease spread.

  2) COMPLEX contagion : a node becomes active only if a *fraction* (theta)
                         of its neighbors are already active. Social
                         reinforcement from multiple peers is required, as with
                         the adoption of a costly or risky new behavior.

The contrast between these mechanisms is a central theme in computational
social science and in the study of social information flow. This small
simulation demonstrates the difference hands-on.

Author: Protap Mollick
"""

import networkx as nx
import numpy as np
import matplotlib.pyplot as plt


# --- Reproducibility -------------------------------------------------------
# Fixing the seed makes every run produce identical results, which is
# essential for reproducible research.
RNG = np.random.default_rng(seed=42)


def build_social_network(n_nodes=200, k_neighbors=6, rewire_prob=0.1):
    """
    Build a 'small-world' social network (Watts-Strogatz model).

    Why small-world? Real social networks share two properties:
      - high clustering  : your friends tend to be friends with each other
      - short paths      : any two people are connected in only a few steps
    The Watts-Strogatz model reproduces both, making it a realistic (but
    simple) approximation of a social network.
    """
    G = nx.watts_strogatz_graph(n_nodes, k_neighbors, rewire_prob, seed=42)
    return G


def run_simple_contagion(G, seeds, p=0.15, max_rounds=50):
    """
    Simulate SIMPLE contagion.

    Rule: in each round, for every INACTIVE node, each of its ACTIVE
    neighbors independently tries to activate it with probability `p`.
    A single successful neighbor is enough to activate the node.

    Returns: a list giving the FRACTION of active nodes after each round.
    """
    active = set(seeds)                      # currently active nodes
    history = [len(active) / G.number_of_nodes()]

    for _ in range(max_rounds):
        newly_active = set()
        for node in G.nodes():
            if node in active:
                continue                     # already active, skip
            # how many of this node's neighbors are active?
            active_neighbors = [nb for nb in G.neighbors(node) if nb in active]
            # each active neighbor gets one chance to infect with probability p
            for _ in active_neighbors:
                if RNG.random() < p:
                    newly_active.add(node)
                    break                    # one success is enough
        active |= newly_active               # add the newly activated nodes
        history.append(len(active) / G.number_of_nodes())
        if not newly_active:                 # stop if nothing new happened
            break
    return history


def run_complex_contagion(G, seeds, theta=0.30, max_rounds=50):
    """
    Simulate COMPLEX contagion.

    Rule: a node becomes active only if at least a fraction `theta` (e.g. 30%)
    of its neighbors are already active. A single active neighbor is not
    enough -- social reinforcement is required.

    Returns: a list giving the fraction of active nodes after each round.
    """
    active = set(seeds)
    history = [len(active) / G.number_of_nodes()]

    for _ in range(max_rounds):
        newly_active = set()
        for node in G.nodes():
            if node in active:
                continue
            neighbors = list(G.neighbors(node))
            if not neighbors:
                continue
            active_neighbors = [nb for nb in neighbors if nb in active]
            fraction_active = len(active_neighbors) / len(neighbors)
            # activate only once the threshold is crossed
            if fraction_active >= theta:
                newly_active.add(node)
        active |= newly_active
        history.append(len(active) / G.number_of_nodes())
        if not newly_active:
            break
    return history


def pad(history, length):
    """Extend a short history with its last value (to align the plots)."""
    if len(history) < length:
        history = history + [history[-1]] * (length - len(history))
    return history


def main():
    # 1) Build the network
    G = build_social_network(n_nodes=200, k_neighbors=6, rewire_prob=0.1)
    print(f"Network built: {G.number_of_nodes()} nodes, "
          f"{G.number_of_edges()} edges")
    print(f"Average clustering: {nx.average_clustering(G):.3f}")

    # 2) Use the same seed (initially active) nodes for both mechanisms so the
    #    comparison is fair.
    seeds = [int(x) for x in RNG.choice(G.number_of_nodes(), size=5, replace=False)]
    print(f"Seed nodes (initially active): {seeds}\n")

    # 3) Run both contagion processes
    simple = run_simple_contagion(G, seeds, p=0.15)
    complex_ = run_complex_contagion(G, seeds, theta=0.30)

    # 4) Report the results
    print(f"SIMPLE  contagion: reached {simple[-1]*100:.1f}% of nodes "
          f"in {len(simple)-1} rounds")
    print(f"COMPLEX contagion: reached {complex_[-1]*100:.1f}% of nodes "
          f"in {len(complex_)-1} rounds")

    # 5) Plot and save the comparison
    longest = max(len(simple), len(complex_))
    simple_p = pad(simple, longest)
    complex_p = pad(complex_, longest)

    plt.figure(figsize=(8, 5))
    plt.plot(range(longest), simple_p, marker="o", label="Simple contagion (p=0.15)")
    plt.plot(range(longest), complex_p, marker="s", label="Complex contagion (theta=0.30)")
    plt.xlabel("Round (time)")
    plt.ylabel("Fraction of network active")
    plt.title("Information spreading: Simple vs Complex contagion")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("contagion_comparison.png", dpi=150)
    print("\nPlot saved -> contagion_comparison.png")


if __name__ == "__main__":
    main()
