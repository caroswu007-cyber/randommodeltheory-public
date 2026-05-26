"""
Network module for RSM v0.3.

Implements preferential attachment (Barabási), homophily, and strong/weak ties.
Used to amplify cumulative advantage.

Preferential-attachment network with lucky-neighbor feedback on event rates.
"""

from __future__ import annotations

import random
import networkx as nx
from dataclasses import dataclass


@dataclass
class NetworkParams:
    enable_network: bool = True
    mode: str = "BA_Homophily"  # "OFF", "BA", "Homophily", "BA_Homophily"
    m: int = 3  # Barabási m parameter (new edges per node)
    k: int = 5  # target avg degree for homophily (not fully dynamic yet)
    decay_rate: float = 0.98  # edge weight decay per step
    delta_lambda: float = 0.02  # feedback strength when neighbor gets lucky (canonical default)
    strong_tie_threshold: float = 0.7


class RSNetwork:
    """Dynamic network with preferential attachment and homophily."""

    def __init__(self, n_agents: int, params: NetworkParams | None = None, rng: random.Random | None = None) -> None:
        self.params = params or NetworkParams()
        self.rng = rng or random.Random()
        self.n_agents = n_agents
        self.G = nx.Graph()

        if self.params.enable_network and self.params.mode != "OFF":
            self._initialize_network()

    def _initialize_network(self) -> None:
        """Initialize with Barabási-Albert + homophily bias."""
        if self.params.mode in ("BA", "BA_Homophily"):
            self.G = nx.barabasi_albert_graph(self.n_agents, self.params.m, seed=self.rng.randint(0, 10000))
        else:
            # Simple random graph as fallback
            self.G = nx.erdos_renyi_graph(self.n_agents, 0.01, seed=self.rng.randint(0, 10000))

        # Add initial weights
        for u, v in self.G.edges():
            self.G[u][v]["weight"] = self.rng.random()

    def step(self, lucky_agents: list[int]) -> None:
        """Apply network feedback: lucky neighbors increase event rate of connected agents."""
        if not self.params.enable_network or self.params.mode == "OFF" or not self.G:
            self.last_feedback = {}
            return

        feedback = {i: 0.0 for i in range(self.n_agents)}

        for agent in lucky_agents:
            if agent not in self.G:
                continue
            for neighbor in self.G.neighbors(agent):
                w = self.G[agent][neighbor].get("weight", 0.5)
                feedback[neighbor] += w * self.params.delta_lambda

        self.last_feedback = feedback

        # Decay all edge weights slightly (simulates relationship fade)
        for u, v, d in self.G.edges(data=True):
            d["weight"] = max(0.01, d.get("weight", 0.5) * self.params.decay_rate)

    def get_average_degree(self) -> float:
        if len(self.G) == 0:
            return 0.0
        return sum(dict(self.G.degree()).values()) / len(self.G)

    def get_strong_tie_count(self) -> int:
        """Count edges with weight > strong_tie_threshold."""
        if not self.G.edges():
            return 0
        return sum(1 for u, v, d in self.G.edges(data=True) if d.get("weight", 0.5) > self.params.strong_tie_threshold)

    def __str__(self) -> str:
        if not self.params.enable_network:
            return "Network(OFF)"
        return f"Network({self.params.mode}, nodes={self.n_agents}, edges={self.G.number_of_edges()})"
