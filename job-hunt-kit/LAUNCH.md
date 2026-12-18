# Launch kit

Goal: 10 USD net before 31 Dec 2026. At 19 USD on Gumroad (10% + 0.50 fee) one sale nets about 16.60, so **one sale** reaches the goal.

## Positioning

- **Who**: experienced product managers, strong at product, no AI shipping experience, who want AI PM roles.
- **Their problem**: everyone says "build a project to show AI skills". Doing that alone is hard, and the alternatives are free templates with nothing to practise on, or courses costing hundreds to thousands of dollars.
- **Product**: AI PM Playground. A hands-on practice project in the browser. You are the PM for an AI feature and make the calls: find the failures in real-looking outputs, calibrate a grader, set gates, ship or hold. You are scored against an experienced reviewer and export a case study. The download adds Claude skills that repeat the same steps on your own product.
- **Free hook**: Mission 1 at https://pm-job-hunt-kit.vercel.app/playground.html
- **Credibility**: every case page lists interview questions candidates have reported, each with a link to the site that reported it and, where the site names one, the company (OpenAI, Anthropic, Meta, Glean). These are second-hand reports, paraphrased, not verified with the companies; say "reported", never "confirmed". The answer key is not yet reviewed by a practitioner, so do not describe it as an expert's until a named reviewer signs off (see `REVIEWERS.md`).
- **Do not compete on**: number of skills or templates (free libraries with hundreds exist), or on being a course.
- **Later, if this sells**: more scenarios (an agent, a retrieval feature, a recommendation model) are the natural path to a higher priced bundle.

## 1. Gumroad listing (about 5 minutes, owner only)

- **Name**: AI PM Playground
- **Type**: Digital product
- **Price**: 19 USD
- **File**: `ai-pm-playground-v3.zip` (in Google Drive, not in this public repo).
- **URL slug**: `ai-pm-playground`
- **Summary**: Practise the AI PM job before you have it. A hands-on project for PMs moving into AI roles.
- **Tags**: ai product manager, evals, product management, interview prep, career change, claude
- **Description**:

> Your team wants to ship an AI feature on Friday. Should they?
>
> AI PM Playground is a practice project for experienced product managers moving into AI roles. You get a realistic AI feature, its outputs, the policy it should follow, and the decision.
>
> Each mission is built around a question AI product interviews ask (how bad is the hallucination problem, how do you design evals you can trust, how do you decide it is good enough to launch) and ends with how to answer it from what you just did.
>
> **Mission 1: Find the failures.** Review 12 drafts from a support reply model. Pass or fail each and name the failure. Then compare with an experienced reviewer.
> **Mission 2: Calibrate a grader.** Three automatic graders score the same drafts. One passes 11 of 12. Work out which you would trust.
> **Mission 3: Ship or hold.** A second version removes the dangerous errors and starts refusing valid requests at nearly three times the model cost. Set your gates and make the call.
> **Case study.** Export a one page write-up built from your own labels, gates and decision.
>
> Then do it on something real: the download includes twelve Claude skills, among them eval-plan, failure-spec, agent-or-workflow, ai-teardown and ai-resume-bridge, that coach you through the same steps on your own product or a company you are targeting.
>
> You get one zip: the playground as a single file that runs offline in any browser, the skills, and a short guide. No code, no sign up. About an hour for the playground.
>
> Honest limits: the scenario is written for the exercise and no live model is called. A practice case study is not the same as having shipped, and it says so. No outcome is guaranteed. Refund within 14 days if it is not useful.
>
> Try Mission 1 free first: https://pm-job-hunt-kit.vercel.app/playground.html
>
> Independent product, not affiliated with Anthropic.

After publishing, the product link goes into `BUY_URL` at the top of `build.py` (then run `python3 build.py` to regenerate the site) and into `BUY_URL` in `site/playground.html`.

## 2. Posts (owner posts, edit freely)

### LinkedIn

> The advice every PM gets about moving into AI is "build a project". Nobody says how.
>
> So I built the project. It is a small simulation: your team wants to ship an AI feature on Friday, and you are the PM. You read 12 drafts the model wrote, decide which ones should never reach a customer, and then see what an experienced reviewer caught that you missed.
>
> Most people pass at least one draft that is fluent, friendly and wrong. That is the whole lesson of AI product work in fifteen minutes.
>
> Mission 1 is free and runs in your browser, no sign up. Link in the comments. Tell me your score.

First comment: https://pm-job-hunt-kit.vercel.app/playground.html

### LinkedIn, question-led version (try this one first)

> "ChatGPT hallucinations went up 15% after a model update. What would you do?"
>
> Candidates report being asked this in AI PM interviews. Most experienced PMs I know can talk about it. Few have ever done it: opened the outputs, found the failures, decided whether it ships.
>
> I am building practice cases for exactly that. Six so far, each tied to interview questions candidates have reported, with the source linked. The first one is playable: a model drafts support replies, the team wants to ship Friday, and you read 12 drafts and decide which should never reach a customer.
>
> Most people pass at least one that is fluent, friendly and wrong.
>
> Free, in the browser, no sign up. Link in the comments. Tell me your score, and which case I should build next.

First comment: https://pm-job-hunt-kit.vercel.app

### Short version (X, Threads, Bluesky)

> PMs moving into AI are told to "build a project". I built one you can play:
>
> Your team wants to ship an AI feature Friday. Read 12 model outputs, catch the failures, compare with an expert reviewer.
>
> Free, 15 min, no sign up. What did you score?
> https://pm-job-hunt-kit.vercel.app/playground.html

### Communities (only where self promotion is allowed, read the rules first)

Lead with the free mission and ask people to share their catch rate. The score is the hook.

### Direct message to five PMs who want to move into AI roles

> Hey [name], I made a 15 minute simulation of the part of AI PM work nobody teaches: reading model outputs and catching the failures. Free, in the browser: https://pm-job-hunt-kit.vercel.app/playground.html. Curious what you score and whether it felt useful.

## 3. Tracking

Gumroad emails the account address on each sale. The daily scheduled check totals those and reads page views from Vercel Web Analytics, including views of `/playground.html` and of the `/voted/` pages (votes for cases in development and interest in the reviewed tier).
