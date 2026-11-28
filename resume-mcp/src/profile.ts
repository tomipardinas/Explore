import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

export interface Experience {
  company: string;
  title: string;
  start: string;
  end: string | null;
  location: string;
  highlights: string[];
  skills: string[];
}

export interface Project {
  name: string;
  description: string;
  url: string | null;
  skills: string[];
}

export interface Profile {
  basics: {
    name: string;
    headline: string;
    location: string;
    summary: string;
    yearsOfExperience: number;
    links: Record<string, string>;
    preferredContact: string;
  };
  workAuthorization: {
    requiresSponsorship: boolean;
    statement: string;
    openToRemote: boolean;
    openToRelocation: boolean;
    timezones: string[];
  };
  targetRoles: string[];
  experience: Experience[];
  projects: Project[];
  skills: Record<string, string[]>;
  education: { institution: string; degree: string; start: string; end: string }[];
  languages: { language: string; level: string }[];
}

const here = dirname(fileURLToPath(import.meta.url));
const DEFAULT_PATH = resolve(here, "../data/profile.json");

/** Read the profile fresh on every call so edits to profile.json show up without a restart. */
export function loadProfile(path = process.env.PROFILE_PATH ?? DEFAULT_PATH): Profile {
  const { _note, ...profile } = JSON.parse(readFileSync(path, "utf8"));
  return profile as Profile;
}

const norm = (s: string) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");

export function allSkills(p: Profile): string[] {
  const set = new Set<string>();
  for (const list of Object.values(p.skills)) list.forEach((s) => set.add(s));
  p.experience.forEach((e) => e.skills.forEach((s) => set.add(s)));
  p.projects.forEach((pr) => pr.skills.forEach((s) => set.add(s)));
  return [...set];
}

export interface SearchHit {
  source: string;
  text: string;
}

/** Simple keyword search over experience, projects and skills. Every term must appear. */
export function searchProfile(p: Profile, query: string): SearchHit[] {
  const terms = norm(query).split(/\s+/).filter(Boolean);
  if (terms.length === 0) return [];
  const matches = (text: string) => terms.every((t) => norm(text).includes(t));
  const hits: SearchHit[] = [];

  for (const e of p.experience) {
    const where = `${e.title} @ ${e.company}`;
    for (const h of e.highlights) if (matches(`${h} ${e.skills.join(" ")}`)) hits.push({ source: where, text: h });
    if (matches(e.title)) hits.push({ source: where, text: `Role: ${e.title}` });
  }
  for (const pr of p.projects) {
    if (matches(`${pr.name} ${pr.description} ${pr.skills.join(" ")}`))
      hits.push({ source: `Project: ${pr.name}`, text: pr.description });
  }
  for (const s of allSkills(p)) if (matches(s)) hits.push({ source: "Skills", text: s });
  if (matches(p.basics.summary)) hits.push({ source: "Summary", text: p.basics.summary });
  return hits;
}

export interface JobFit {
  matchedSkills: { skill: string; evidence: string[] }[];
  skillsNotMentioned: string[];
  workAuthorization: string;
  note: string;
}

/**
 * Keyword-based fit check: which of the candidate's skills appear in the job description,
 * with evidence from their experience. It doesn't judge seniority or culture; the calling
 * agent should reason over the evidence itself.
 */
export function evaluateJobFit(p: Profile, jobDescription: string): JobFit {
  const jd = norm(jobDescription);
  const matched: JobFit["matchedSkills"] = [];
  const unmatched: string[] = [];
  for (const skill of allSkills(p)) {
    // Match singular or plural either way ("LLM" in the post matches the skill "LLMs").
    const stem = norm(skill).replace(/s$/, "").replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    const re = new RegExp(`\\b${stem}s?\\b`);
    if (re.test(jd)) {
      const evidence = p.experience
        .filter((e) => e.skills.some((s) => norm(s) === norm(skill)))
        .map((e) => `${e.title} @ ${e.company}`);
      matched.push({ skill, evidence });
    } else {
      unmatched.push(skill);
    }
  }
  return {
    matchedSkills: matched,
    skillsNotMentioned: unmatched,
    workAuthorization: p.workAuthorization.statement,
    note: "Keyword overlap only. Use get_experience and search_profile for detail before judging fit.",
  };
}

export function toMarkdown(p: Profile): string {
  const b = p.basics;
  const lines = [
    `# ${b.name}`,
    `**${b.headline}** · ${b.location}`,
    "",
    b.summary,
    "",
    `Work authorization: ${p.workAuthorization.statement} Remote: ${p.workAuthorization.openToRemote ? "yes" : "no"}.`,
    "",
    "## Experience",
  ];
  for (const e of p.experience) {
    lines.push(`### ${e.title}, ${e.company} (${e.start} – ${e.end ?? "present"})`);
    e.highlights.forEach((h) => lines.push(`- ${h}`));
    lines.push("");
  }
  lines.push("## Projects");
  p.projects.forEach((pr) => lines.push(`- **${pr.name}**: ${pr.description}${pr.url ? ` (${pr.url})` : ""}`));
  lines.push("", "## Skills");
  for (const [cat, list] of Object.entries(p.skills)) lines.push(`- ${cat}: ${list.join(", ")}`);
  lines.push("", "## Education");
  p.education.forEach((ed) => lines.push(`- ${ed.degree}, ${ed.institution} (${ed.start}–${ed.end})`));
  lines.push("", "## Languages");
  p.languages.forEach((l) => lines.push(`- ${l.language}: ${l.level}`));
  lines.push("", "## Links");
  for (const [k, v] of Object.entries(b.links)) lines.push(`- ${k}: ${v}`);
  return lines.join("\n");
}
