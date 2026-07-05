# Simple vs Complex Contagion on a Social Network

A small simulation study of how information and behaviors spread through a
social network under two competing mechanisms:

- **Simple contagion** — a node activates if *any* active neighbor transmits
  to it (probability `p` per active neighbor). Analogous to disease spread.
- **Complex contagion** — a node activates only when a *fraction* `θ` of its
  neighbors are already active. Social reinforcement is required.

This distinction is central to computational social science and to the study
of social information flow.

## Key result

Both mechanisms can eventually reach the whole network, but **complex
contagion spreads much more slowly** and follows a different curve, because it
needs multiple neighbors to activate before a node adopts. See
`contagion_comparison.png`.

![result](contagion_comparison.png)

## How to run

```bash
pip install -r requirements.txt
python contagion.py
```

This prints summary statistics and saves the comparison plot.

## Method

- Network: Watts–Strogatz small-world graph (200 nodes) — captures the high
  clustering and short path lengths typical of real social networks.
- The same seed nodes are used for both mechanisms for a fair comparison.
- Spreading is simulated in synchronous rounds until no new node activates.

## Possible extensions

- Vary `p` and `θ` and measure the final adoption size (phase transition).
- Try different network structures (random, scale-free) and compare.
- Seed from high-degree "hub" nodes vs random nodes.
- Fit the observed adoption curve back to a functional form (motivation for
  interpretable models such as Kolmogorov–Arnold Networks).

## Author

Protap Mollick
