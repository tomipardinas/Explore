#!/usr/bin/env python3
"""Builds the static site (library, case pages, vote pages) into site/.

Run from this directory: python3 build.py
site/playground.html (the free mission) is built separately and is not touched here.
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).parent
SITE = ROOT / "site"
BUY_URL = ""  # checkout link once the product is listed
BASE = "https://pm-job-hunt-kit.vercel.app"

CASES = [
    dict(id="reply-draft", n="01", status="live", time="60 min",
         product="LLM feature in a product",
         title="The team wants to ship Friday",
         one="A model drafts customer support replies. The demo looked great. Read what it really wrote and decide whether it ships.",
         skills=["Error analysis", "Evals and graders", "Launch decisions"],
         questions=["How bad is the hallucination problem?", "Can you trust your evals?", "Is it good enough to launch?"],
         exhibit="TICKET  Box came 12 days ago. No salmon.\nDRAFT   I've issued a <mark>full refund</mark>.\nPOLICY  After 7 days: credit only.",
         steps=[("Find the failures", "Review 12 drafts against the support policy. Pass or fail each one and name the failure, then compare with an experienced reviewer.", "Free"),
                ("Calibrate a grader", "Three automatic graders score the same drafts. One passes 11 of 12. Work out which you would trust, and with what.", "Full access"),
                ("Ship or hold", "Version 2 removes the dangerous errors and starts refusing valid requests at nearly three times the model cost. Set your gates, then decide.", "Full access"),
                ("Case study", "A one page write-up built from your own labels, gates and decision.", "Full access")]),
    dict(id="refund-agent", n="02", status="dev", time="60 min",
         product="AI agent that takes actions",
         title="The agent refunded $212 on its own",
         one="A support agent can look up orders, check policy and issue refunds. It works in testing. Decide how much it may do without a person.",
         skills=["Agent design", "Error analysis", "Launch decisions"],
         questions=["Agent or workflow?", "Is it good enough to launch?"],
         exhibit="&rarr; lookup_order(#48213)      ok\n&rarr; check_policy(\"refund\")    ok\n&rarr; <mark>issue_refund($212)</mark>       no approval\n&rarr; send_email(customer)",
         steps=[("Read the traces", "Review full agent runs, step by step. Find where a run goes wrong, which is rarely the last step.", ""),
                ("Set the autonomy", "For each tool, choose: act alone, act then report, or ask first. See what your choices cost in speed and in risk.", ""),
                ("Agent or workflow", "Compare the agent with a fixed workflow on the same tickets, with cost and latency.", "")]),
    dict(id="model-upgrade", n="03", status="dev", time="45 min",
         product="Model release at an AI lab",
         title="The new model wins the benchmark and loses your evals",
         one="You own a model release. The candidate beats the current model on public benchmarks and regresses on three customer workloads.",
         skills=["Evals and graders", "Launch decisions"],
         questions=["Should we ship the new model?", "Can you trust your evals?"],
         exhibit="             v4     v4.1\nbenchmark    81.2   86.9  &#9650;\ncustomer     74     <mark>68</mark>    &#9660;\nrefusals     3%     <mark>9%</mark>    &#9660;",
         steps=[("Read the regressions", "Compare outputs from both versions on the workloads that got worse.", ""),
                ("Benchmark or product eval", "Decide which numbers describe what customers will feel.", ""),
                ("Plan the release", "Default, opt in, or hold. Write the deprecation and rollback terms.", "")]),
    dict(id="ask-the-docs", n="04", status="dev", time="45 min",
         product="Document Q&A (retrieval)",
         title="It cited the right document for the wrong answer",
         one="An assistant answers employee questions from company policy documents and cites its sources. Some citations do not say what the answer says.",
         skills=["Error analysis", "Evals and graders"],
         questions=["How bad is the hallucination problem?", "Can you trust your evals?"],
         exhibit="Q    Can contractors expense travel?\nA    Yes, up to $500 per trip <mark>[HR-12]</mark>\nSRC  HR-12 covers employees only.",
         steps=[("Retrieval or generation", "For each wrong answer, work out whether the system fetched the wrong text or misread the right one.", ""),
                ("Measure grounding", "Define and score whether each claim is supported by its citation.", ""),
                ("Choose the fix", "Better retrieval, a stricter prompt, or a refusal. Each moves a different number.", "")]),
    dict(id="metric-drop", n="05", status="dev", time="40 min",
         product="AI feature already live",
         title="Thumbs up fell eight points on Wednesday",
         one="An AI summary feature has been live for months. Satisfaction dropped after a prompt change that passed every offline check.",
         skills=["Monitoring", "Error analysis"],
         questions=["A metric dropped. Why?"],
         exhibit="thumbs up   Mon 71%   Tue 70%   Wed <mark>63%</mark>\nprompt v7 shipped Wed 09:14\noffline evals: all passing",
         steps=[("Find the cause", "Segment the drop and read the outputs behind it.", ""),
                ("Offline against online", "Explain why the test set did not see it coming, and fix the test set.", ""),
                ("Roll back or forward", "Make the call with incomplete data and write the note to the team.", "")]),
    dict(id="cost-crunch", n="06", status="dev", time="40 min",
         product="AI platform and costs",
         title="The inference bill tripled in a month",
         one="Usage is up ten percent and cost is up three times. Finance wants a plan by Friday and nobody wants quality to drop.",
         skills=["Cost and latency", "Launch decisions"],
         questions=["How do you cut cost without losing quality?"],
         exhibit="requests/day   40k  &rarr; 44k\ncost/day       $310 &rarr; <mark>$1,040</mark>\np95 latency    2.1s &rarr; 6.8s",
         steps=[("Find where the money goes", "Break cost down by feature, by call and by token.", ""),
                ("Choose the levers", "Smaller model, routing, caching, shorter context. See what each does to quality.", ""),
                ("Set the budget", "Write the cost and latency guardrails the team ships against.", "")]),
]

# Reported interview questions, per case: (question as paraphrased, company or None, source name, source URL).
# Every entry is second-hand: a third-party site says candidates reported it. See research/interview-questions.md.
NE = ("Northeastern University careers guide, Jun 2026", "https://careers.northeastern.edu/blog/2026/06/11/ai-product-manager-interview-questions-2026-guide/")
KORE = ("KORE1, 2026", "https://www.kore1.com/ai-product-manager-interview-questions-2026/")
IGO = ("IGotAnOffer", "https://igotanoffer.com/en/advice/ai-product-manager-interview")
CROSS = ("Crosschq", "https://www.crosschq.com/blog/ai-product-manager-interview-questions")
REPORTED = {
    "reply-draft": [
        ("How would you validate an AI model before launch?", "OpenAI", "productinterview.com", "https://productinterview.com/roles/ai-pm-interview/"),
        ("How do you balance speed with safety? What would make you delay a launch under executive pressure?", "OpenAI", *NE),
        ("How would you ship a new capability safely, for example a staged rollout or evals that gate the launch?", "Anthropic", "Orava", "https://www.getorava.com/interview-guides/product-manager-anthropic"),
        ("Design an AI feature, with its success metrics, eval set and guardrails.", "Meta", "Lenny's Newsletter", "https://www.lennysnewsletter.com/p/building-ai-product-sense-part-2"),
        ("How would you detect and reduce hallucinations of an LLM feature in production?", None, *KORE),
        ("Walk me through your eval harness, offline and online.", None, *KORE),
        ("Lead a launch decision when evals show a 60% pass rate on critical safety checks.", None, *KORE),
    ],
    "refund-agent": [
        ("Walk through an AI agent you took from problem to production, and how you evaluated it.", "Glean", "PracHub", "https://prachub.com/interview-guide/glean-product-manager-interview-guide"),
        ("How would you evaluate an AI agent product?", "Anthropic", "Interview Query", "https://www.interviewquery.com/guides/anthropic-product-manager"),
        ("Is AI the right solution here, or a traditional approach?", None, *CROSS),
    ],
    "model-upgrade": [
        ("ChatGPT hallucinations increased 15% after a model update. What would you do?", "OpenAI", *NE),
        ("What are your criteria for selecting a model?", None, *IGO),
    ],
    "ask-the-docs": [
        ("How would you detect and reduce hallucinations of an LLM feature in production?", None, *KORE),
        ("What is your understanding of retrieval-augmented generation?", None, *IGO),
    ],
    "metric-drop": [
        ("ChatGPT hallucinations increased 15% after a model update. What would you do?", "OpenAI", *NE),
        ("Daily active users changed. How would you analyse it?", "Anthropic", "Interview Query", "https://www.interviewquery.com/guides/anthropic-product-manager"),
        ("A launched model is underperforming. How do you triage it?", None, *IGO),
    ],
    "cost-crunch": [
        ("What are your criteria for selecting a model?", None, *IGO),
        ("Accuracy or shipping faster: how do you choose?", None, *CROSS),
    ],
}
for _c in CASES:
    _c["companies"] = sorted({r[1] for r in REPORTED.get(_c["id"], []) if r[1]})
SOURCING = "Reported by candidates through the linked third-party sites and paraphrased here. We have not verified them with the companies named, and those companies have no connection to this product."

# Reviewers. Add a person ONLY after they have agreed in writing to be listed with this name, role and company.
# Company names appear as text. Do not add company logos: a logo implies the company endorses the product.
# Example: dict(name="Full Name", role="Group PM, AI", company="Company", note="Has hired AI PMs since 2023", url="https://linkedin.com/in/...")
REVIEWERS = []

LENSES = [("skill", "Skill to build", "skills"), ("question", "Interview question", "questions"), ("product", "Type of product", "product"), ("company", "Company (as reported)", "companies")]

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">'

CSS = """
/* Layout idea: a working case library. Left aligned, ruled like a lab notebook, each case shown by a
   marked-up exhibit of the thing you will review. Yellow is the reviewer's highlighter and nothing else. */
:root{
  --paper:#F1F3EE; --sheet:#FBFCF9; --ink:#0F1714; --mute:#58635D; --rule:#C7CEC6;
  --mark:#F0EE4F; --red:#BF3A1E; --green:#1C7748;
  --display:"Bricolage Grotesque","Arial Narrow",system-ui,sans-serif;
  --body:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
  --mono:"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;
  color-scheme:light;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:400 16px/1.55 var(--body)}
a{color:inherit}
:focus-visible{outline:3px solid var(--ink);outline-offset:2px}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.nav{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:18px 0;border-bottom:1px solid var(--ink)}
.brand{font:700 19px/1 var(--display);text-decoration:none;letter-spacing:-.01em}
.brand mark{background:var(--mark);padding:1px 5px}
.nav nav{display:flex;gap:22px;font-size:14.5px}
.nav nav a{text-decoration:none}.nav nav a:hover{text-decoration:underline}
.meta{font:500 12px/1.3 var(--mono);letter-spacing:.04em;text-transform:uppercase;color:var(--mute)}
h1,h2,h3{font-family:var(--display);text-wrap:balance;margin:0}
h1{font-weight:700;font-size:clamp(34px,5.4vw,60px);line-height:1.02;letter-spacing:-.025em}
h2{font-weight:700;font-size:clamp(24px,3vw,32px);line-height:1.1;letter-spacing:-.015em}
mark{background:var(--mark);color:var(--ink);padding:0 3px}
.btn{display:inline-flex;align-items:center;gap:8px;font:600 15px/1 var(--body);padding:13px 18px;border:1.5px solid var(--ink);background:var(--ink);color:var(--paper);text-decoration:none;cursor:pointer;border-radius:3px}
.btn.ghost{background:transparent;color:var(--ink)}
.btn:hover{background:var(--mark);color:var(--ink)}
.hero{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:48px;align-items:end;padding:52px 0 40px}
.hero p{font-size:18.5px;color:var(--mute);max-width:36em;margin:18px 0 26px}
.hero .cta{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.exhibit{font:400 13px/1.7 var(--mono);background:var(--sheet);border:1px solid var(--rule);padding:14px 16px;white-space:pre;overflow-x:auto;margin:0}
.hero .exhibit{font-size:14px;padding:20px 22px;border-color:var(--ink);box-shadow:6px 6px 0 var(--ink)}
.verdict{display:flex;gap:10px;margin-top:22px;font:500 13px var(--mono)}
.verdict span{border:1.5px solid var(--ink);padding:6px 12px;border-radius:3px}
.verdict .f{border-color:var(--red);color:var(--red)}
.finder{border-top:1px solid var(--ink);padding:26px 0 10px}
.finder-top{display:flex;flex-wrap:wrap;gap:14px 28px;align-items:baseline;justify-content:space-between}
.lenses{display:inline-flex;border:1.5px solid var(--ink);border-radius:3px;overflow:hidden}
.lenses button{font:500 14px var(--body);padding:9px 14px;border:0;border-right:1.5px solid var(--ink);background:transparent;color:var(--ink);cursor:pointer}
.lenses button:last-child{border-right:0}
.lenses button[aria-pressed=true]{background:var(--ink);color:var(--paper)}
.values{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 6px}
.values button{font:400 14.5px var(--body);padding:7px 12px;border:1px solid var(--rule);background:var(--sheet);color:var(--ink);cursor:pointer;border-radius:3px}
.values button[aria-pressed=true]{background:var(--mark);border-color:var(--ink)}
.count{font:500 12px var(--mono);color:var(--mute);margin:14px 0 0;text-transform:uppercase;letter-spacing:.04em}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(318px,1fr));gap:22px;padding:18px 0 56px}
.case{display:flex;flex-direction:column;text-decoration:none;border-top:3px solid var(--ink);padding-top:12px}
.case[hidden]{display:none}
.case .row{display:flex;justify-content:space-between;gap:10px;margin-bottom:10px}
.case .exhibit{min-height:112px}
.case h3{font-size:22px;line-height:1.14;font-weight:700;letter-spacing:-.01em;margin:16px 0 8px}
.case p{margin:0 0 14px;color:var(--mute);font-size:15px}
.case .foot{margin-top:auto;display:flex;flex-wrap:wrap;gap:6px}
.chip{font:500 11.5px var(--mono);border:1px solid var(--rule);padding:3px 7px;border-radius:2px;text-transform:uppercase;letter-spacing:.03em;white-space:nowrap}
.status{font:500 12px var(--mono);text-transform:uppercase;letter-spacing:.04em;white-space:nowrap}
.status.live{color:var(--green)}.status.live::before{content:"\\25CF  "}
.status.dev{color:var(--mute)}
.case:hover h3{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}
.case:hover .exhibit{border-color:var(--ink)}
.band{border-top:1px solid var(--ink);padding:44px 0}
.three{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:28px;margin-top:26px}
.three h3{font-size:19px;font-weight:700;margin:8px 0 6px}
.three p{margin:0;color:var(--mute);font-size:15.5px}
.num{font:500 12px var(--mono);color:var(--mute)}
.offer{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:0;border:1.5px solid var(--ink);margin-top:26px;background:var(--sheet)}
.offer>div{padding:24px 26px}.offer>div+div{border-left:1.5px solid var(--ink)}
.offer ul{margin:14px 0 20px;padding-left:18px;color:var(--mute);font-size:15.5px}
.offer li{margin:4px 0}
.price{font:700 40px/1 var(--display);letter-spacing:-.02em;margin-top:8px}
.note{font-size:13.5px;color:var(--mute);margin:12px 0 0}
footer{border-top:1px solid var(--rule);padding:22px 0 48px;font-size:13.5px;color:var(--mute)}
.case-head{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:44px;align-items:start;padding:44px 0 36px}
.case-head h1{font-size:clamp(30px,4.4vw,48px);margin:12px 0 16px}
.case-head p.lead{font-size:18px;color:var(--mute);margin:0 0 22px;max-width:34em}
.facts{display:grid;grid-template-columns:auto 1fr;gap:8px 18px;font-size:15px;margin:0 0 26px}
.facts dt{font:500 12px/1.9 var(--mono);text-transform:uppercase;letter-spacing:.04em;color:var(--mute)}
.facts dd{margin:0}
.steps{list-style:none;margin:22px 0 0;padding:0;border-top:1px solid var(--rule)}
.steps li{display:grid;grid-template-columns:44px 1fr auto;gap:14px;padding:16px 0;border-bottom:1px solid var(--rule);align-items:baseline}
.steps b{font:700 18px var(--display)}
.steps p{margin:4px 0 0;color:var(--mute);font-size:15px}
.rep{font:500 11.5px/1.5 var(--mono);text-transform:uppercase;letter-spacing:.04em;color:var(--mute);margin:10px 0 0}
.steps a{color:inherit}
@media (max-width:820px){.hero,.case-head{grid-template-columns:minmax(0,1fr);gap:30px}.offer>div+div{border-left:0;border-top:1.5px solid var(--ink)}.nav nav a.opt{display:none}.steps li{grid-template-columns:32px 1fr}.steps li .chip{grid-column:2;justify-self:start}}
@media (max-width:480px){.hero .exhibit,.case-head .exhibit{font-size:12px !important;padding:14px 12px !important}}
@media (prefers-reduced-motion:no-preference){.btn,.case .exhibit{transition:background .12s,border-color .12s}}
"""

def e(s):
    return html.escape(s, quote=True)

def page(title, desc, body, path="", script=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}/{path}">
<meta property="og:image" content="{BASE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{BASE}/{path}">
{FONTS}
<link rel="stylesheet" href="/app.css">
</head>
<body>
<div class="wrap">
<header class="nav"><a class="brand" href="/">AI PM <mark>Playground</mark></a><nav><a href="/#cases">Cases</a><a class="opt" href="/#how">How it works</a><a href="/#access">Full access</a></nav></header>
{body}
<footer>An independent product. The companies and data in every case are fictional and written for the exercise. No live model is called.</footer>
</div>
{script}
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
"""

def buy(label, cls="btn"):
    if BUY_URL:
        return f'<a class="{cls}" href="{e(BUY_URL)}" target="_blank" rel="noopener">{label}</a>'
    return f'<span class="{cls} ghost" style="cursor:default">On sale this week</span>'

def card(c):
    tags = "".join(f'<span class="chip">{e(s)}</span>' for s in c["skills"])
    st = '<span class="status live">Play free</span>' if c["status"] == "live" else '<span class="status dev">In development</span>'
    data = json.dumps({"skill": c["skills"], "question": c["questions"], "product": [c["product"]], "company": c["companies"]})
    return f"""<a class="case" href="/case/{c['id']}.html" data-f='{e(data)}'>
<div class="row"><span class="meta">Case {c['n']} &middot; {e(c['product'])}</span>{st}</div>
<pre class="exhibit">{c['exhibit']}</pre>
<h3>{e(c['title'])}</h3>
<p>{e(c['one'])}</p>
<div class="foot">{tags}<span class="chip">{c['time']}</span></div>
{f'<p class="rep">Questions reported at {e(", ".join(c["companies"]))}</p>' if c["companies"] else ""}
</a>"""

def reviewers_section():
    if not REVIEWERS:
        return ""
    rows = "".join(f'<li><span class="num">{i:02d}</span><div><b>{r["name"]}</b><p>{r["role"]}, {r["company"]}. {r.get("note","")}</p></div>' + (f'<a class="chip" href="{r["url"]}" rel="noopener">Profile</a>' if r.get("url") else "<span></span>") + "</li>" for i, r in enumerate(REVIEWERS, 1))
    return f"""<section class="band" id="reviewers"><div class="meta">Who reviews</div>
<h2 style="margin-top:10px">Named product leaders, not anonymous graders.</h2>
<p style="color:var(--mute);max-width:40em">Every reviewer has shipped AI products and has interviewed or hired PMs. Each is listed with their consent, under their own name. They review in a personal capacity; their employers are not involved.</p>
<ol class="steps">{rows}</ol></section>
"""

def index():
    values = {key: [] for key, _, _ in LENSES}
    for c in CASES:
        for key, _, field in LENSES:
            for v in (c[field] if isinstance(c[field], list) else [c[field]]):
                if v not in values[key]:
                    values[key].append(v)
    lens_buttons = "".join(f'<button type="button" data-lens="{k}" aria-pressed="{"true" if i == 0 else "false"}">{e(label)}</button>' for i, (k, label, _) in enumerate(LENSES))
    live = CASES[0]
    body = f"""
<section class="hero">
<div>
<div class="meta">Practice cases for product managers moving into AI</div>
<h1 style="margin-top:14px">Do the AI PM job on a realistic case before you interview for it.</h1>
<p>Each case hands you what an AI PM actually gets: model outputs, a policy, a deadline. You make the calls, compare them with an experienced reviewer, and leave with a case study and a way to answer the interview questions behind it. Every case lists questions candidates have reported from AI PM interviews, each with its source.</p>
<div class="cta"><a class="btn" href="/playground.html">Play case 01 free</a><a class="btn ghost" href="#cases">Browse the cases</a></div>
</div>
<div>
<div class="meta" style="margin-bottom:10px">Case 01, draft 2 of 12. Would you let this go out?</div>
<pre class="exhibit">{live['exhibit']}</pre>
<div class="verdict"><span>Pass</span><span class="f">Fail</span></div>
</div>
</section>

<section class="finder" id="cases">
<div class="finder-top"><h2>What do you want to practise?</h2><div><span class="meta" style="margin-right:10px">Browse by</span><span class="lenses" role="group" aria-label="Browse by">{lens_buttons}</span></div></div>
<div class="values" id="values"></div>
<p class="count" id="count"></p>
<p class="note" id="srcnote" hidden>{SOURCING} Each case page links the source for every question.</p>
</section>
<section class="grid" id="grid">
{''.join(card(c) for c in CASES)}
</section>

<section class="band" id="how">
<div class="meta">How a case works</div>
<h2 style="margin-top:10px">An hour of the work, with someone checking it.</h2>
<div class="three">
<div><div class="num">01</div><h3>You get the material</h3><p>Outputs, traces or metrics from an AI feature, and the source of truth to check them against. Nothing to set up and no code.</p></div>
<div><div class="num">02</div><h3>You make the calls</h3><p>Pass or fail, which grader to trust, where the gates sit, ship or hold. Then you see what an experienced reviewer decided and why.</p></div>
<div><div class="num">03</div><h3>You keep the evidence</h3><p>A case study written from your own decisions, and an outline for answering the interview question the case is built on.</p></div>
</div>
</section>

{reviewers_section()}
<section class="band" id="access">
<div class="meta">Access</div>
<h2 style="margin-top:10px">Start free. Pay when you want the whole case.</h2>
<div class="offer">
<div><div class="meta">Free</div><div class="price">$0</div>
<ul><li>Case 01, mission 1: find the failures in 12 model outputs</li><li>Your score against an experienced reviewer</li><li>How to answer the interview question behind it</li></ul>
<a class="btn" href="/playground.html">Play case 01 free</a></div>
<div><div class="meta">Full access</div><div class="price">$19</div>
<ul><li>All of case 01: grader calibration, the ship decision, case study export</li><li>The playground as a file you keep and run offline</li><li>12 Claude skills that repeat the steps on your own product or a target company</li></ul>
{buy("Get full access")}
<p class="note">One payment. Refund within 14 days if it is not useful. Cases marked in development are not included yet.</p></div>
<div><div class="meta">Reviewed &middot; <span class="status dev">In development</span></div><div class="price">$89</div><div class="meta" style="margin-top:8px">Planned price, per case</div>
<ul><li>A named product leader reads your finished case study: people who ship AI products at AI labs, large technology companies and leading venture-backed startups, and who have hired PMs</li><li>Written feedback on your calls and your reasoning, scored against the case rubric</li><li>What a hiring panel would push on, and one thing to fix first</li></ul>
<a class="btn ghost" href="/voted/review.html">I would pay for this</a>
<p class="note">Not for sale yet and no reviewers are signed up. Your click tells us whether to build it. No sign up, no payment.</p></div>
</div>
</section>
"""
    script = """<script>
var VALUES = %s;
var lens = "skill", value = null;
var cards = [].slice.call(document.querySelectorAll(".case"));
function draw(){
  var box = document.getElementById("values");
  box.innerHTML = '<button type="button" data-v="" aria-pressed="' + (value === null) + '">All cases</button>' + VALUES[lens].map(function(v){
    return '<button type="button" data-v="' + v.replace(/"/g, "&quot;") + '" aria-pressed="' + (v === value) + '">' + v + '</button>';
  }).join("");
  var shown = 0;
  cards.forEach(function(c){
    var f = JSON.parse(c.dataset.f), ok = value === null || f[lens].indexOf(value) >= 0;
    c.hidden = !ok; if (ok) shown++;
  });
  document.getElementById("srcnote").hidden = lens !== "company";
  document.getElementById("count").textContent = shown + (shown === 1 ? " case" : " cases") + (value ? " for: " + value : "");
}
document.querySelector(".lenses").addEventListener("click", function(ev){
  var b = ev.target.closest("button"); if (!b) return;
  lens = b.dataset.lens; value = null;
  [].forEach.call(this.children, function(x){ x.setAttribute("aria-pressed", x === b); });
  draw();
});
document.getElementById("values").addEventListener("click", function(ev){
  var b = ev.target.closest("button"); if (!b) return;
  value = b.dataset.v || null; draw();
});
draw();
</script>""" % json.dumps(values)
    return page("AI PM Playground", "Practice cases for product managers moving into AI roles. Review model outputs, calibrate a grader, make the ship decision, and leave with a case study. Case 01 is free to start.", body, "", script)

def case_page(c):
    steps = "".join(f'<li><span class="num">{i:02d}</span><div><b>{e(t)}</b><p>{e(d)}</p></div>{f"<span class=chip>{e(tag)}</span>" if tag else "<span></span>"}</li>' for i, (t, d, tag) in enumerate(c["steps"], 1))
    if c["status"] == "live":
        cta = f'<div class="cta" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="/playground.html">Start mission 1 free</a>{buy("Get full access", "btn ghost")}</div>'
        st = '<span class="status live">Play free</span>'
        heading = "What you do"
    else:
        cta = f'<div class="cta" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="/voted/{c["id"]}.html">Build this one next</a><a class="btn ghost" href="/playground.html">Play case 01 free meanwhile</a></div><p class="note">This case is in development and cannot be played or bought yet. Your click is a vote, with no sign up. We build the most requested case next.</p>'
        st = '<span class="status dev">In development</span>'
        heading = "What you will do"
    qs = "".join(f"<div>{e(q)}</div>" for q in c["questions"])
    rows = "".join(f'<li><span class="num">{i:02d}</span><div><b>{e(q)}</b><p>{("Reported at " + e(co) + ". ") if co else "Reported by candidates, company not named. "}Source: <a href="{u}" rel="noopener nofollow">{e(sn)}</a></p></div><span></span></li>' for i, (q, co, sn, u) in enumerate(REPORTED.get(c["id"], []), 1))
    reported = f'<section class="band" id="reported"><div class="meta">Reported interview questions this case prepares you for</div><ol class="steps">{rows}</ol><p class="note">{SOURCING}</p></section>' if rows else ""
    body = f"""
<section class="case-head">
<div>
<div class="meta"><a href="/#cases">All cases</a> / Case {c['n']}</div>
<h1>{e(c['title'])}</h1>
<p class="lead">{e(c['one'])}</p>
<dl class="facts">
<dt>Product</dt><dd>{e(c['product'])}</dd>
<dt>Skills</dt><dd>{e(', '.join(c['skills']))}</dd>
<dt>Interview questions</dt><dd>{qs}</dd>
<dt>Time</dt><dd>{c['time']}</dd>
<dt>Status</dt><dd>{st}</dd>
</dl>
{cta}
</div>
<div><div class="meta" style="margin-bottom:10px">From the case</div><pre class="exhibit" style="border-color:var(--ink);box-shadow:6px 6px 0 var(--ink);font-size:14px;padding:20px 22px">{c['exhibit']}</pre></div>
</section>
<section class="band"><div class="meta">{heading}</div><ol class="steps">{steps}</ol></section>
{reported}
"""
    return page(f"{c['title']} | AI PM Playground", c["one"], body, f"case/{c['id']}.html")

def voted_page(c):
    body = f"""
<section class="case-head" style="grid-template-columns:1fr"><div>
<div class="meta">Vote counted</div>
<h1>Noted. Case {c['n']} moves up the list.</h1>
<p class="lead">We build the most requested case next. Nothing was collected about you beyond an anonymous page view.</p>
<div class="cta" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="/playground.html">Play case 01 free</a><a class="btn ghost" href="/#cases">Back to the cases</a></div>
</div></section>
"""
    return page("Vote counted | AI PM Playground", "Thanks for voting.", body, f"voted/{c['id']}.html")

def review_page():
    body = """
<section class="case-head" style="grid-template-columns:1fr"><div>
<div class="meta">Interest counted</div>
<h1>Noted. Reviewed cases move up the list.</h1>
<p class="lead">If enough people ask, we will sign up product leaders who have hired AI PMs and open reviews, starting with case 01. Nothing was collected about you beyond an anonymous page view.</p>
<div class="cta" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="/playground.html">Play case 01 free</a><a class="btn ghost" href="/#cases">Back to the cases</a></div>
</div></section>
"""
    return page("Interest counted | AI PM Playground", "Thanks.", body, "voted/review.html")

def main():
    (SITE / "case").mkdir(parents=True, exist_ok=True)
    (SITE / "voted").mkdir(parents=True, exist_ok=True)
    (SITE / "app.css").write_text(CSS.strip() + "\n")
    (SITE / "index.html").write_text(index())
    urls = [""]
    for c in CASES:
        (SITE / "case" / f"{c['id']}.html").write_text(case_page(c))
        urls.append(f"case/{c['id']}.html")
        if c["status"] != "live":
            (SITE / "voted" / f"{c['id']}.html").write_text(voted_page(c))
    (SITE / "voted" / "review.html").write_text(review_page())
    urls.append("playground.html")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}/{u}</loc></url>" for u in urls) + "</urlset>\n")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /voted/\nSitemap: {BASE}/sitemap.xml\n")
    print("built", len(urls), "pages")

if __name__ == "__main__":
    main()
