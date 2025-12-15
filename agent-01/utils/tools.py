"""
Tools and actions module.
Contains all available actions that the agent can perform.
"""


def calculate(what):
    """
    Runs a calculation and returns the result.
    Uses Python eval, so be careful with input validation.

    Args:
        what: A string containing a mathematical expression

    Returns:
        The result of the calculation
    """
    return eval(what)


def average_dog_weight(name):
    """
    Returns the average weight of a dog breed.

    Args:
        name: The breed name of the dog

    Returns:
        A string describing the average weight
    """
    if name in "Scottish Terrier":
        return "Scottish Terriers average 20 lbs"
    elif name in "Border Collie":
        return "a Border Collies average weight is 37 lbs"
    elif name in "Toy Poodle":
        return "a toy poodles average weight is 7 lbs"
    else:
        return "An average dog weights 50 lbs"


# Registry of all known actions
known_actions = {
    "calculate": calculate,
    "average_dog_weight": average_dog_weight
}
