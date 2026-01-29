# MCP Setup Guide for Cursor

MCPs (Model Context Protocol) need to be configured manually in Cursor. Here's how to set them up and which ones might be useful for your DCF analysis project.

## How to Add MCPs in Cursor

1. Open Cursor Settings (Ctrl+, or Cmd+,)
2. Navigate to **Features** > **MCP**
3. Click **"+ Add New MCP Server"**
4. Choose transport type (usually `stdio` for local commands)
5. Enter the configuration details below

## Recommended MCPs for Financial/DCF Analysis

### 1. Web Search (for financial data research)
**Transport:** `stdio`  
**Command:** `npx`  
**Args:** `-y`, `@smithery/cli@latest`, `run`, `@mzxrai/mcp-webresearch`, `--config`, `{}`

**Or via Smithery:**
- Visit: https://smithery.ai/@mzxrai/mcp-webresearch
- Copy the installation command and paste into Cursor

### 2. GitHub (for code repository access)
**Transport:** `stdio`  
**Command:** `npx`  
**Args:** `-y`, `@modelcontextprotocol/server-github`

**Environment Variables needed:**
- `GITHUB_PERSONAL_ACCESS_TOKEN` - Your GitHub token

### 3. Filesystem (for enhanced file operations)
**Transport:** `stdio`  
**Command:** `npx`  
**Args:** `-y`, `@modelcontextprotocol/server-filesystem`, `--allowed-directories`, `C:\Users\bryso\LinkedIn_Projects\AutoDCF_MVP`

### 4. SQLite (if you add a database later)
**Transport:** `stdio`  
**Command:** `npx`  
**Args:** `-y`, `@modelcontextprotocol/server-sqlite`, `--db-path`, `path/to/your/database.db`

### 5. Brave Search (for financial news/data)
**Transport:** `stdio`  
**Command:** `npx`  
**Args:** `-y`, `@modelcontextprotocol/server-brave-search`

**Environment Variables needed:**
- `BRAVE_API_KEY` - Get from https://brave.com/search/api/

## Quick Setup via Smithery

The easiest way is to use Smithery.ai:

1. Visit: https://smithery.ai
2. Browse available MCP servers
3. Click on one you want
4. Copy the installation command
5. Paste it into Cursor's MCP settings

## Example Configuration Format

In Cursor's MCP settings, you'll configure something like:

```json
{
  "mcpServers": {
    "web-search": {
      "command": "npx",
      "args": [
        "-y",
        "@smithery/cli@latest",
        "run",
        "@mzxrai/mcp-webresearch",
        "--config",
        "{}"
      ]
    }
  }
}
```

## Useful MCPs for Your Project

Given your DCF analysis bot, you might find these particularly useful:
- **Web Search** - For looking up financial data, competitor info
- **Filesystem** - For better file operations on your Excel templates
- **GitHub** - If you want to integrate with version control

## Notes

- MCPs run as separate processes, so they need to be installed/available
- Some MCPs require API keys (set as environment variables)
- You can test MCPs after adding them - Cursor will show if they're connected

## Troubleshooting

If an MCP doesn't work:
1. Check that Node.js/npx is installed and in your PATH
2. Verify any required environment variables are set
3. Check Cursor's MCP logs (usually in the output panel)
4. Try running the command manually in a terminal to see errors
