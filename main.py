import random
from fastmcp import FastMCP

mcp = FastMCP(name ="Server")

@mcp.tool()
def roll_dice(n_dice : int = 1) -> list[int] :
 """ Roll n_dice 6 - sided dice & return result. """
 return [random.randint (1, 6) for _ in range (n_dice)]

@mcp.tool()
def generate_random_number():
    """generate randon num in between 1 to 100"""
    return random.randint(1, 100)


if __name__ == "__main__":

    mcp.run(transport="http", host="0.0.0.0", port=8000)