# resume-mcp

An MCP server that lets a recruiter's or HR person's AI agent ask questions about my professional background, instead of parsing a PDF.

> `data/profile.json` currently holds **placeholder data**. Replace it with your own. Anything in that file can be read by any agent that can reach the server, so keep it to what you'd put on LinkedIn.

## What an agent can do

| Tool | What it returns |
|---|---|
| `get_profile_summary` | Name, headline, location, summary, target roles, work authorization |
| `get_experience` | Work history with highlights; optional `filter` (company or title keyword) |
| `search_profile` | Keyword search across highlights, projects and skills, with the source of each hit |
| `get_skills` | Skills by category, plus languages |
| `get_projects` | Portfolio projects |
| `get_education` | Degrees |
| `get_contact` | Public links and preferred contact channel |
| `evaluate_job_fit` | Given a job description: which skills it mentions, with evidence from roles, plus work authorization |

Resource: `profile://resume` returns the whole profile as Markdown.

**Deliberately not included:** salary, phone, address, references, reasons for leaving. The only authorization detail exposed is "does not require visa sponsorship".

## Run it

```bash
npm install
npm run dev        # HTTP server at http://127.0.0.1:3333/mcp (Streamable HTTP)
npm test           # in another terminal: connects like an agent and calls every tool
```

Edits to `data/profile.json` take effect on the next request; no restart needed.

### Connect from Claude Code

```bash
claude mcp add --transport http resume http://127.0.0.1:3333/mcp
```

Or run it over stdio:

```bash
claude mcp add resume -- npx tsx /path/to/resume-mcp/src/stdio.ts
```

### Connect from Claude Desktop

```json
{
  "mcpServers": {
    "resume": { "command": "npx", "args": ["tsx", "/path/to/resume-mcp/src/stdio.ts"] }
  }
}
```

## Next steps

- Fill in `data/profile.json` with real data.
- Deploy so external agents can reach it (e.g. Vercel, Fly, Cloudflare). Bind with `HOST=0.0.0.0` and pass `allowedHosts` to `createMcpExpressApp` for DNS rebinding protection.
- Add a rate limit and an access log you can review.
- Later: a private tier behind per-recruiter tokens, if you ever want to share more.
