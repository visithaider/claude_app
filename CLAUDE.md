# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python package implementing document-related tools for converting and processing document formats. The tools are exposed through an MCP (Model Context Protocol) server interface for seamless integration with AI assistants.

## Common Development Commands

### Setup
```bash
# Create a virtual env and activate it
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install the package in development mode
uv pip install -e .
```

### Running the MCP Server
```bash
# Start the MCP server
uv run src/app/main.py
```

### Testing
```bash
# Run all tests
uv run pytest

# Run a specific test file
uv run pytest tests/test_document.py

# Run tests with verbose output
uv run pytest -v
```

## Code Architecture

### Main Components

1. **MCP Server (`main.py`)**: The entry point that initializes the FastMCP server and registers tools.

2. **Tools (`tools/` directory)**:
   - `math.py`: Simple mathematical operations (e.g., addition)
   - `document.py`: Document conversion tools using markitdown library

3. **Tests (`tests/` directory)**: Pytest-based tests for validating tool functionality.

### Tool Registration Pattern

Tools are defined as Python functions and registered with the MCP server using the decorator pattern:

```python
from mcp.server.fastmcp import FastMCP
from src.app.tools.math import add

mcp = FastMCP("docs")
mcp.tool()(add)
```

### Tool Definition Standards

Tools should follow these conventions:
- Begin with a one-line summary
- Provide detailed explanation of functionality
- Explain when to use (and not use) the tool
- Include usage examples with expected input/output
- Use `Field` from pydantic for parameter descriptions

Example:
```python
from pydantic import Field

def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does")
) -> ReturnType:
    """Comprehensive docstring here"""
    # Implementation
```

## Dependencies

Key dependencies include:
- `markitdown[docx,pdf]`: For document conversion to markdown
- `mcp[cli]==1.8.0`: Model Context Protocol implementation
- `pydantic>=2.11.3`: Data validation and settings management
- `pytest>=8.3.5`: Testing framework

## Project Structure
```
├── src/                 # Source code directory
│   └── app/            # Main application package
│       ├── __init__.py # Package initializer
│       ├── main.py     # MCP server entry point
│       └── tools/      # Tool implementations
│           ├── __init__.py # Tools package initializer
│           ├── math.py     # Mathematical tools
│           └── document.py # Document processing tools
├── tests/               # Test suite
│   ├── __init__.py      # Test package init
│   └── test_document.py # Document tool tests
├── pyproject.toml       # Project configuration
└── README.md           # Setup and usage instructions
```

## GitHub Actions Workflow Guidelines

When working with the automated GitHub Actions workflow:

1. Always create PRs targeting the `master` branch
2. Ask questions on the issue before implementing if requirements are ambiguous
3. Follow existing code style and test patterns in this repository
4. Only modify files that are directly relevant to the issue
5. Link every PR back to its issue with "Closes #&lt;number&gt;"
6. Use branch naming convention: `claude/issue-{number}`
7. When responding to `@claude fix this: &lt;feedback&gt;` comments, update the PR accordingly