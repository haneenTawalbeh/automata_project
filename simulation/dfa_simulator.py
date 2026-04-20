def simulate_dfa(dfa, string):
    current = dfa.start

    for ch in string:
        if (current, ch) not in dfa.transitions:
            return False
        current = dfa.transitions[(current, ch)]

    return current in dfa.accept
