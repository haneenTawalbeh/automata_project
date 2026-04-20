#!/usr/bin/env python3

from automata.dfa import DFA
from automata.nfa import NFA
from simulation.dfa_simulator import simulate_dfa
from simulation.nfa_simulator import simulate_nfa


# =========================
# 🔵 DFA TEST
# =========================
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

print("====== DFA TEST ======")
print("Input: 101 ->", simulate_dfa(dfa, "101"))
print("Input: 000 ->", simulate_dfa(dfa, "000"))
print("Input: 111 ->", simulate_dfa(dfa, "111"))


# =========================
# 🟣 NFA TEST
# =========================
nfa = NFA(
    states={0, 1, 2},
    alphabet={"a", "b"},
    transitions={
        (0, 'ε'): {1, 2},
        (1, 'a'): {1},
        (2, 'b'): {2}
    },
    start=0,
    accept={1, 2}
)

print("\n====== NFA TEST ======")
print("Input: a ->", simulate_nfa(nfa, "a"))
print("Input: b ->", simulate_nfa(nfa, "b"))
print("Input: ab ->", simulate_nfa(nfa, "ab"))
print("Input: empty ->", simulate_nfa(nfa, ""))
