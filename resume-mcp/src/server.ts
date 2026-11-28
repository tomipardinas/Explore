import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod";
import { loadProfile, searchProfile, evaluateJobFit, toMarkdown, allSkills } from "./profile.js";

const INSTRUCTIONS = `This server holds one candidate's professional profile, written by the candidate.
Use it to answer recruiter and hiring-manager questions about their background.
Start with get_profile_summary. Use search_profile to find evidence for a specific skill or domain,
and evaluate_job_fit with a job description to see overlap. The profile is self-reported:
cite which role or project a claim comes from. Contact the candidate through the channel in get_contact.`;

const json = (data: unknown) => ({
  content: [{ type: "text" as const, text: JSON.stringify(data, null, 2) }],
});

export function createServer(): McpServer {
  const server = new McpServer(
    { name: "resume-mcp", version: "0.1.0" },
    { instructions: INSTRUCTIONS },
  );

  const readOnly = { readOnlyHint: true, openWorldHint: false };

  server.registerTool(
    "get_profile_summary",
    {
      title: "Profile summary",
      description: "Name, headline, location, summary, years of experience, target roles and work authorization.",
      annotations: readOnly,
    },
    async () => {
      const p = loadProfile();
      return json({ ...p.basics, targetRoles: p.targetRoles, workAuthorization: p.workAuthorization });
    },
  );

  server.registerTool(
    "get_experience",
    {
      title: "Work experience",
      description: "Work history with highlights. Optionally filter by company or title keyword.",
      inputSchema: { filter: z.string().optional().describe("Company or title keyword, e.g. 'payments'") },
      annotations: readOnly,
    },
    async ({ filter }) => {
      const p = loadProfile();
      const f = filter?.toLowerCase();
      const roles = f
        ? p.experience.filter((e) => `${e.company} ${e.title}`.toLowerCase().includes(f))
        : p.experience;
      return json(roles);
    },
  );

  server.registerTool(
    "search_profile",
    {
      title: "Search profile",
      description: "Keyword search across experience highlights, projects and skills. Returns matching evidence with its source.",
      inputSchema: { query: z.string().min(1).describe("One or more keywords, e.g. 'fraud' or 'LLM evaluation'") },
      annotations: readOnly,
    },
    async ({ query }) => {
      const hits = searchProfile(loadProfile(), query);
      return json(hits.length ? hits : { hits: [], note: `No mention of "${query}" in the profile.` });
    },
  );

  server.registerTool(
    "get_skills",
    {
      title: "Skills",
      description: "Skills grouped by category, plus languages spoken.",
      annotations: readOnly,
    },
    async () => {
      const p = loadProfile();
      return json({ byCategory: p.skills, all: allSkills(p), languages: p.languages });
    },
  );

  server.registerTool(
    "get_projects",
    { title: "Projects", description: "Side and portfolio projects with links.", annotations: readOnly },
    async () => json(loadProfile().projects),
  );

  server.registerTool(
    "get_education",
    { title: "Education", description: "Degrees and institutions.", annotations: readOnly },
    async () => json(loadProfile().education),
  );

  server.registerTool(
    "get_contact",
    {
      title: "Contact and links",
      description: "Public profile links and the candidate's preferred way to be contacted.",
      annotations: readOnly,
    },
    async () => {
      const b = loadProfile().basics;
      return json({ links: b.links, preferredContact: b.preferredContact });
    },
  );

  server.registerTool(
    "evaluate_job_fit",
    {
      title: "Evaluate job fit",
      description:
        "Paste a job description. Returns which of the candidate's skills it mentions, with evidence from their roles, and their work authorization.",
      inputSchema: { job_description: z.string().min(20).describe("Full text of the job post") },
      annotations: readOnly,
    },
    async ({ job_description }) => json(evaluateJobFit(loadProfile(), job_description)),
  );

  server.registerResource(
    "resume",
    "profile://resume",
    { title: "Full resume", description: "The whole profile as Markdown.", mimeType: "text/markdown" },
    async (uri) => ({ contents: [{ uri: uri.href, mimeType: "text/markdown", text: toMarkdown(loadProfile()) }] }),
  );

  return server;
}
