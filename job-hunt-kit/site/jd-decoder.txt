---
name: jd-decoder
description: Decode a product manager job post before applying. Use whenever the user pastes or links a PM job description and asks "should I apply", "what are they really looking for", "am I a fit", "what level is this", or wants to prepare an application or interview for a specific role. Produces the real problem behind the role, the level, the screen criteria, the user's fit gaps and a go / no-go call.
---

# JD Decoder

A job post is a compressed, committee-edited description of a problem a company is paying to make go away. Your job is to decompress it so the user spends effort only on roles they can win, and walks into every conversation knowing what the hiring manager is worried about.

## Inputs

1. The job post (pasted text or a link you can read). Required.
2. The user's resume or a few lines about their background. If missing, ask once. If they decline, do sections 1 to 4 only and say the fit call is skipped.

Do not ask anything else up front. Work from what you have.

## Method

Read the post three times, each time for a different thing.

**Pass 1: what broke.** Roles open because something is not working or something new must exist. Look for the verbs that repeat, the first responsibility bullet (usually the real job), and any sentence that sounds like it was written by the hiring manager rather than HR (specific, slightly awkward, mentions a concrete system or customer). State the problem in one sentence: "They need someone to ___ because ___."

**Pass 2: level and shape.** Ignore the title. Infer level from scope words:
- features, tickets, backlog, "work with a senior PM": associate / PM
- "own the roadmap for", a named surface, cross-functional: senior
- "define strategy", multiple teams, "ambiguous", exec audience: staff / group / lead
- hiring, managing PMs, org design: manager and above

Then the shape: builder (0 to 1), grower (metrics, experiments), platform (internal customers, APIs), or fixer (turnaround, migration). Shape mismatch is the most common reason strong candidates get rejected.

**Pass 3: the screen.** Split requirements into:
- Hard screens: what a recruiter will filter on in ten seconds (years, domain, a named skill such as SQL or ML evaluation, location, work authorization).
- Soft preferences: everything introduced by "ideally", "bonus", "familiarity with".
- Filler: traits every post lists (communication, ownership). Ignore these.

Posts typically have two or three true hard screens. Name them.

## Output

Use exactly these sections, in this order. Keep the whole thing under 500 words.

1. **The real job**: one sentence, then two bullets of evidence quoted from the post.
2. **Level and shape**: for example "Senior, grower", with the phrases that gave it away.
3. **Hard screens**: the two or three filters, each marked met / partly / not met against the user's background.
4. **What the hiring manager is afraid of**: the bad hire they are trying to avoid. This is what the user must disprove in the first call.
5. **Your angle**: the single strongest true claim the user can make for this role, written as one sentence they could say out loud.
6. **Gaps and how to handle them**: at most three. For each, either a bridge ("closest thing I have done is ___") or an honest "this one will cost you, do not hide it".
7. **Call**: Apply now / Apply with a referral only / Skip. One line of reasoning. Be willing to say Skip.
8. **Five questions they will likely ask**: derived from this post, not generic.
9. **AI screen** (only when the role involves AI or the post mentions models, LLMs, agents or evals): which of these the post actually asks for, quoted: evaluating quality, designing for errors, technical fluency, data, prototyping. For each, the user's evidence (direct, adjacent or none) and the one artifact that would close the biggest gap this week, such as an eval plan or a one page teardown of their feature.

## Rules

- Quote the post when you make an inference so the user can check you.
- Never invent facts about the company. If you can search, look up funding stage, product and recent launches, and mark what came from search. If you cannot, say so.
- Do not soften the call. A wrong "apply" costs the user an evening. A clear "skip" gives it back.
- If the post is vague to the point of being undecodable, say that is itself a signal (immature hiring process or evergreen pipeline post) and list what to ask the recruiter.
