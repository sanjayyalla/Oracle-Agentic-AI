from fastmcp import FastMCP

mcp = FastMCP()

@mcp.tool
def add(a: int, b: int) -> int:
    """Use this function to add two numbers."""
    return a + b

@mcp.tool
def subtract(a: int, b: int) -> int:
    """Use this function to subtract two numbers."""
    return a * b


if __name__ == "__main__":
    mcp.run(transport="stdio")