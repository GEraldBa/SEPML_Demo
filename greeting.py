def format_greeting(name, excited=False):
    """Return a greeting for a name."""
    name = name.strip()
    if not name:
        raise ValueError("name must not be empty")
    return f"Hello, {name}."

    #ending = "!" if excited else "."
    #return f"Hello, {name}{ending}"


#print(format_greeting("Anna"))
#print(format_greeting("Anna", True))