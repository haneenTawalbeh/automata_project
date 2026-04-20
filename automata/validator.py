def validate_dfa(dfa):
    # start state لازم يكون موجود
    if dfa.start not in dfa.states:
        return False

    # لازم لكل state و symbol يكون في transition
    for state in dfa.states:
        for symbol in dfa.alphabet:
            if (state, symbol) not in dfa.transitions:
                return False

    return True
