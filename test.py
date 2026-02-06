import random
from fastmcp import FastMCP

mcp=FastMCP(name="Demo")

@mcp.tool
def add_num(a:float,b:float)->float:
    """add two numbers"""
    return a+b


if __name__=="__main__":
    mcp.run()
