from mcp.server.fastmcp import FastMCP
from app.tools.math import add
from app.tools.document_path import document_path_to_markdown

mcp = FastMCP("docs")

mcp.tool()(add)
mcp.tool()(document_path_to_markdown)

if __name__ == "__main__":
    mcp.run()
