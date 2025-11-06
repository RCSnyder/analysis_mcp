# analysis-mcp

A FastMCP server for critical thinking and multi-perspective analysis of current affairs.

## Features

**Cognitive Tools:**
- `deconstruct_claim` - Break down claims into assumptions, evidence, and implications
- `compare_positions` - Analyze topics across multiple ideological perspectives
- `apply_lens` - Examine events through 9 analytical lenses (historical, economic, geopolitical, etc.)

## Quick Start with Claude Desktop

1. **Install via uvx** (recommended):

Edit your Claude Desktop config file:
- **MacOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

Add this to the `mcpServers` section:

```json
{
  "mcpServers": {
    "analysis-mcp": {
      "command": "uvx",
      "args": [
        "git+https://github.com/YOUR_USERNAME/analysis_mcp",
        "analysis-mcp"
      ]
    }
  }
}
```

2. **Restart Claude Desktop**

3. **Verify installation**: Look for the 🔌 icon in Claude Desktop showing the analysis-mcp server is connected

## Alternative: Local Development Installation

If you want to modify the code or run it locally:

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/analysis_mcp.git
cd analysis_mcp

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install in editable mode
pip install -e ".[dev]"

# Run tests
pytest -v

# Run server directly (for testing)
python -m analysis_mcp.server
```

For local development in Claude Desktop, update your config to point to the local path:

```json
{
  "mcpServers": {
    "analysis-mcp": {
      "command": "python",
      "args": [
        "-m",
        "analysis_mcp.server"
      ],
      "cwd": "/absolute/path/to/analysis_mcp",
      "env": {
        "PYTHONPATH": "/absolute/path/to/analysis_mcp/src"
      }
    }
  }
}
```

## Usage Examples

Once connected to Claude Desktop, you can use these tools:

```
Analyze this claim: "AI will replace all human jobs within 10 years"
```

```
Compare progressive vs conservative perspectives on universal basic income
```

```
Apply an economic lens to analyze: "Federal Reserve raises interest rates"
```

## Available Lenses

- **historical** - Compare to precedents and patterns
- **economic** - Analyze resource flows and incentives  
- **geopolitical** - Examine power balances and strategy
- **psychological** - Identify biases and manipulation
- **technological** - Explore tech's role and impact
- **sociocultural** - Analyze identity and narratives
- **philosophical** - Apply ethical frameworks
- **systems** - Map feedback loops and leverage points
- **media** - Deconstruct framing and agenda-setting

## Troubleshooting

**Server not connecting?**
- Verify `uvx` is installed: `pip install uvx`
- Check Claude Desktop logs (Help → View Logs)
- Ensure your config JSON is valid

**Tools not appearing?**
- Restart Claude Desktop after config changes
- Check the 🔌 icon shows "analysis-mcp" as connected

## Contributing

Pull requests welcome! Please run tests before submitting:

```bash
pytest -v
```
