// Connects to the running HTTP server like an external recruiter agent would and calls every tool.
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const url = new URL(process.env.MCP_URL ?? "http://127.0.0.1:3333/mcp");
const client = new Client({ name: "recruiter-agent-smoke-test", version: "0.0.1" });
await client.connect(new StreamableHTTPClientTransport(url));

const text = (r: any) => r.content?.[0]?.text ?? JSON.stringify(r);
const { tools } = await client.listTools();
console.log("tools:", tools.map((t) => t.name).join(", "));

const calls: [string, Record<string, unknown>][] = [
  ["get_profile_summary", {}],
  ["search_profile", { query: "fraud" }],
  ["search_profile", { query: "kubernetes" }],
  ["get_experience", { filter: "acme" }],
  [
    "evaluate_job_fit",
    { job_description: "We're hiring a Senior PM to lead our LLM and RAG platform. SQL and A/B testing required. Payments experience a plus." },
  ],
];
for (const [name, args] of calls) {
  const r = await client.callTool({ name, arguments: args });
  console.log(`\n=== ${name} ${JSON.stringify(args)}\n${text(r).slice(0, 600)}`);
}

const res = await client.readResource({ uri: "profile://resume" });
console.log("\n=== profile://resume (first 300 chars)\n" + (res.contents[0] as any).text.slice(0, 300));
await client.close();
