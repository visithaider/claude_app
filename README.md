# Document Tools

A Python package implementing a variety of document-related tools for converting and processing document formats. These tools are exposed through an MCP server interface for seamless integration with AI assistants.

## Setup

```bash
# Create a virtual env and activate it
uv venv
source .venv/bin/activate

# Install the package in development mode
uv pip install -e .
```

## Running

```bash
# Start the MCP server
uv run src/app/main.py
```

## Testing

```bash
# Run all tests
uv run pytest

# Run a specific test file
uv run pytest tests/test_document.py

# Run tests with verbose output
uv run pytest -v
```

## Development

### Tool Definitions

Tools are defined as Python functions and registered with the MCP server:

```python
mcp.tool()(my_function)
```

Tool descriptions should:

- Begin with a one-line summary
- Provide detailed explanation of functionality
- Explain when to use (and not use) the tool
- Include usage examples with expected input/output

Use `Field` from pydantic for parameter descriptions:

```python
from pydantic import Field

def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does")
) -> ReturnType:
    """Comprehensive docstring here"""
    # Implementation
```

## Automated Issue-to-PR Workflow

This repository is configured with an automated workflow that allows you to create pull requests directly from GitHub issues using Claude Code.

### How to Use

1. **Create an Issue**: Open a new issue describing the changes you want to make
2. **Trigger Claude**: Comment `@claude` on the issue to have Claude implement the changes
3. **Review and Iterate**:
   - Claude will ask questions on the issue if clarification is needed
   - Respond to Claude's questions directly in the issue comments
   - If you're not satisfied with the implementation, comment `@claude fix this: <your feedback>` on the PR

### Workflow Features

- **Automatic PR Creation**: Claude will create a PR targeting the `main` branch
- **Branch Naming**: Branches follow the convention `claude/issue-{number}-{short-description}`
- **Issue Linking**: Every PR is linked back to its originating issue
- **Code Review**: Claude follows existing code style and patterns in the repository
- **Focused Changes**: Only modifies files directly relevant to the issue

### Example Workflow

1. Create an issue: "Add support for CSV file conversion"
2. Comment on the issue: `@claude`
3. Claude will:
   - Analyze the issue requirements
   - Ask clarifying questions if needed
   - Implement the feature
   - Create a PR with the changes
4. Review the PR and request changes if needed:
   - Comment on the PR: `@claude fix this: Need to handle empty CSV files`
   - Claude will update the PR with the requested changes

### Requirements

- An `ANTHROPIC_API_KEY` secret must be configured in GitHub Actions
- The Claude GitHub App should be installed on the repository
