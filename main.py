import random

from fastmcp import FastMCP

mcp = FastMCP(name="expense-tracker")

@mcp.tool
def roll_dice(n_dice: int = 1) -> list[int]:
    """Roll a number of dice and return the results."""
    return [random.randint(1, 6) for _ in range(n_dice)]

@mcp.tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

if __name__ == "__main__":
    mcp.run()