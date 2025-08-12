def say(message):
    """Console output wrapper (isolates I/O from testing/portability)."""
    print(message)

def ask(prompt):
    """Console input wrapper (isolates I/O from testing/portability)."""
    return input(prompt)
