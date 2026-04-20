from automata.nfa import NFA

def simple_symbol(symbol):
    return NFA(
        states={0, 1},
        alphabet={symbol},
        transitions={
            (0, symbol): {1}
        },
        start=0,
        accept={1}
    )
