from mcp.server.fastmcp import FastMCP
from tools.math import add
from tools.document import binary_document_to_markdown

mcp = FastMCP("docs")

mcp.tool()(add)
mcp.tool()(binary_document_to_markdown)

if __name__ == "__main__":
    print("Starting MCP server with SSE transport...")
    mcp.run(transport="sse", mount_path="/mcp")