#!/usr/bin/env python3

from automata.dfa import DFA
from simulation.dfa_simulator import simulate_dfa

# مثال DFA
dfa = DFA(
    states={"q0", "q1"},
    alphabet={"0", "1"},
    transitions={
        ("q0", "0"): "q0",
        ("q0", "1"): "q1",
        ("q1", "0"): "q0",
        ("q1", "1"): "q1",
    },
    start="q0",
    accept={"q1"}
)

print("DFA result:", simulate_dfa(dfa, "101"))


# مثال توليد strings
from utils.generator import generate_strings

print("Generated:", generate_strings({"a", "b"}, 2))
