def greet(name: str) -> str:
    """Return a greeting. An empty name gives a general one."""
    return f"Hello, {name.strip() or 'there'}!"
