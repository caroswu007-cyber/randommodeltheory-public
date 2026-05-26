"""
Macro State Machine for RSM v0.2.

Implements semi-Markov state transitions:
NORMAL -> TECH_BOOM -> SYSTEMIC_CRISIS -> RECOVERY

Used to generate "Green Opportunity Windows" and systemic crises.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from enum import Enum


class MacroStateType(Enum):
    NORMAL = "NORMAL"
    TECH_BOOM = "TECH_BOOM"
    SYSTEMIC_CRISIS = "SYSTEMIC_CRISIS"
    RECOVERY = "RECOVERY"


@dataclass
class MacroParams:
    min_duration: int = 5
    transition_matrix: dict = None  # will be set in __post_init__

    def __post_init__(self):
        if self.transition_matrix is None:
            self.transition_matrix = {
                MacroStateType.NORMAL: {
                    MacroStateType.NORMAL: 0.85,
                    MacroStateType.TECH_BOOM: 0.05,
                    MacroStateType.SYSTEMIC_CRISIS: 0.05,
                    MacroStateType.RECOVERY: 0.05,
                },
                MacroStateType.TECH_BOOM: {
                    MacroStateType.NORMAL: 0.20,
                    MacroStateType.TECH_BOOM: 0.70,
                    MacroStateType.SYSTEMIC_CRISIS: 0.05,
                    MacroStateType.RECOVERY: 0.05,
                },
                MacroStateType.SYSTEMIC_CRISIS: {
                    MacroStateType.NORMAL: 0.10,
                    MacroStateType.TECH_BOOM: 0.05,
                    MacroStateType.SYSTEMIC_CRISIS: 0.50,
                    MacroStateType.RECOVERY: 0.35,
                },
                MacroStateType.RECOVERY: {
                    MacroStateType.NORMAL: 0.40,
                    MacroStateType.TECH_BOOM: 0.10,
                    MacroStateType.SYSTEMIC_CRISIS: 0.05,
                    MacroStateType.RECOVERY: 0.45,
                },
            }


class MacroState:
    """Manages global economic regime. Affects event rate and lucky probability."""

    def __init__(self, params: MacroParams | None = None, rng: random.Random | None = None) -> None:
        self.params = params or MacroParams()
        self.rng = rng or random.Random()
        self.current = MacroStateType.NORMAL
        self.time_in_state = 0
        self.min_duration = self.params.min_duration

    def step(self) -> None:
        self.time_in_state += 1
        if self.time_in_state < self.min_duration:
            return

        transitions = self.params.transition_matrix[self.current]
        r = self.rng.random()
        cum = 0.0
        for next_state, prob in transitions.items():
            cum += prob
            if r <= cum:
                if next_state != self.current:
                    self.current = next_state
                    self.time_in_state = 0
                break

    def get_intensity_multiplier(self) -> float:
        """Event rate (lambda) multiplier."""
        multipliers = {
            MacroStateType.NORMAL: 1.0,
            MacroStateType.TECH_BOOM: 1.5,
            MacroStateType.SYSTEMIC_CRISIS: 2.0,
            MacroStateType.RECOVERY: 1.2,
        }
        return multipliers[self.current]

    def get_lucky_modifier(self) -> float:
        """p_lucky multiplier (lower in crisis)."""
        multipliers = {
            MacroStateType.NORMAL: 1.0,
            MacroStateType.TECH_BOOM: 1.4,
            MacroStateType.SYSTEMIC_CRISIS: 0.4,
            MacroStateType.RECOVERY: 1.1,
        }
        return multipliers[self.current]

    def __str__(self) -> str:
        return f"MacroState({self.current.value}, duration={self.time_in_state})"
