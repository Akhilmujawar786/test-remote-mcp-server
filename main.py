from fastmcp import FastMCP
import random
import json

mcp=FastMCP("simple calculator")

@mcp.tool
def add(a:int,b:int)->int:
    "Add two numbers"
    return a+b
@mcp.tool
def random_number(min_val:int=1,max_val:int=100)->int:
    '''Generate a random number within range'''
    return random.randint(min_val,max_val)

@mcp.resource('info://server')
def server_info()->str:
    '''t information about this server'''
    info={
        'name':'simple calculator',
        'version':'1.0.0',
        'description':'A basic MCP server',
        'tools':['add','random_number'],
        'author':'akhil'
    }
    
if __name__=='__main__':
    mcp.run(transport='http',host='0.0.0.0',port=8000)