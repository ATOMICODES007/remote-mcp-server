from fastmcp import FastMCP
import random 
import json

mcp=FastMCP("something")

@mcp.tool()
def add(a:float,b:float)->float:
    """use this tool to add 2 numbers"""
    return a+b

@mcp.tool()
def roll_ndice(n:int)->list[int]:
    """ use this tool to roll n dice and get the output after rolling them"""
    return [random.randint(1,6) for _ in range(n) ]

@mcp.resource("info://server")
def server_info()->str:
    """get information about this server"""
    info={
        "name":"just a random app to test out remote mcp server",
        "open from ":"30th march,1996",
        "expiry":"17th julu,2027"
    }
    return json.dumps(info,indent=2)

if __name__=="__main__":

    mcp.run(transport="http",host="0.0.0.0",port= 8000)