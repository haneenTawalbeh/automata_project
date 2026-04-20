def epsilon_closure(nfa, states):
    stack = list(states)
    closure = set(states)

    while stack:
        state = stack.pop()

        if (state, 'ε') in nfa.transitions:
            for next_state in nfa.transitions[(state, 'ε')]:
                if next_state not in closure:
                    closure.add(next_state)
                    stack.append(next_state)

    return closure


def simulate_nfa(nfa, string):
    current_states = epsilon_closure(nfa, {nfa.start})

    for ch in string:
        next_states = set()

        for state in current_states:
            if (state, ch) in nfa.transitions:
                next_states.update(nfa.transitions[(state, ch)])

        current_states = epsilon_closure(nfa, next_states)

    for state in current_states:
        if state in nfa.accept:
            return True

    return False
