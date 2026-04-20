def generate_strings(alphabet, max_length):
    result = []

    def backtrack(current):
        if len(current) > max_length:
            return

        result.append(current)

        for ch in alphabet:
            backtrack(current + ch)

    backtrack("")
    return result
