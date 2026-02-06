from fastmcp import FastMCP

mcp=FastMCP(name="rem_server")


@mcp.tool()
def add_number(a:float,b:float):
    """add the two numbers """
    return a+b


if __name__=="__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)