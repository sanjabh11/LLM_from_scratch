Bridging NotebookLM and Antigravity IDE (MacOS) - Guide
hi all

Just spent a few hours wrestling with the Model Context Protocol (MCP) to pipe my NotebookLM knowledge base directly into the Antigravity IDE. The goal was to access all my specs, docs, and meeting transcripts without leaving the code editor.

Here is the "works on my machine" rundown to save you some debugging time.

r/google_antigravity - Bridging NotebookLM and Antigravity IDE (MacOS) - Guide
The Architecture

The main headache was preventing raw log output from corrupting the JSON-RPC stream that the IDE expects. Visualizing the data flow helps to see where the wrapper script fits in:

The Setup & Prerequisites

First off, the auth tool (nlm) is surprisingly picky. It hardcodes a check for /Applications/Google Chrome.app. Even if you’re daily driving Arc or Brave, you must have the official Chrome binary installed for the initialization handshake, or it crashes immediately.

For the install, I stuck with uv to keep the global env clean: uv tool install notebooklm-mcp-cli.

Solving the Auth Loop

Don't bother copying cookies manually; they expire too fast and break the flow. The reliable fix is running nlm login. This spawns a headless Chrome instance that manages the OAuth token rotation automatically. It’s the only way I found to avoid re-authing every hour.

The Implementation (The "Dirty" Part)

I ran into two specific config traps on macOS:

1. The Output Sanitization

The MCP server sometimes leaks raw text logs to stdout. Since Antigravity expects strict JSON, these logs kill the connection. I wrote a quick wrapper to redirect stderr to a temp file, ensuring the pipe stays clean.

Save this as ~/.local/bin/notebooklm-mcp-wrapper (and don't forget chmod +x):

#!/bin/bash
# Redirect stderr to a log file to keep stdout clean for JSON-RPC
# Essential to prevent the IDE connection from dropping due to log pollution
/Users/YOUR_USER/.local/bin/notebooklm-mcp 2>>/tmp/notebooklm-mcp.err
2. The Config Path

On my build of Antigravity, the standard mcp.json location was ignored. I had to force the config into the app-specific directory at ~/.gemini/antigravity/mcp_config.json:

{
  "mcpServers": {
    "notebooklm": {
      "command": "/Users/YOUR_USER/.local/bin/notebooklm-mcp-wrapper",
      "args": [],
      "env": {}
    }
  }
}
You might wonder why I didn't just dump the files into the repo or use a local RAG setup.

It comes down to separation of concerns. I prefer my IDE to stay laser-focused on code, syntax, and git logic. I delegate the "knowledge" layer(PDF specs, OpenClaw docs, messy audio transcripts)to NotebookLM. This keeps the prompt context clean and prevents the repo from getting bloated with non-technical assets.

Plus, NotebookLM is just more robust at parsing "dirty" formats (slides, legacy docs) than standard code indexers like Cursor or Windsurf, which tend to struggle once you leave the safety of formatted Markdown. It’s a pragmatic, low-maintenance solution: no vector DBs to manage, just the docs on Drive and a pipe to the IDE.

Once this is running, the Agentic workflow is absolutely wild.

It’s not just me searching for docs anymore. The IDE Agent can now directly talk to NotebookLM. I can ask it, "Refactor this module based on the reliability constraints in the engineering specs," and the Agent autonomously queries my NotebookLM sources, reads the relevant PDF/transcript, and applies the logic to the code.