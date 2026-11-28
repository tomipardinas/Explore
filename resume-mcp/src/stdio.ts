import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { createServer } from "./server.js";

// For local clients that launch the server as a subprocess (Claude Desktop, Claude Code).
await createServer().connect(new StdioServerTransport());
