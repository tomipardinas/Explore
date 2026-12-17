# AI PM Playground

A small paid digital product for experienced product managers moving into AI roles: a hands-on practice project in the browser, plus Claude skills that repeat the same steps on the buyer's own product.

- `build.py`: generates the case library (`site/index.html`, `site/case/*.html`, `site/voted/*.html`, `site/app.css`). Run `python3 build.py` after editing the `CASES` list. The Vercel project root is `site/`.
- Cases marked in development have a "Build this one next" button that leads to `site/voted/<case>.html`; page views on those pages are the vote count.
- `site/playground.html`: the free build, Mission 1 only. Set `BUY_URL` here and at the top of `build.py` to the checkout link.
- `free/jd-decoder/`: a free sample skill, also served as `site/jd-decoder.zip`.
- `LAUNCH.md`: positioning, store listing copy, launch posts and how sales are tracked.

The full playground (Missions 2 and 3 and the case study export) and the paid skills are deliberately not in this public repository. The full zip lives in the owner's Google Drive as `ai-pm-playground-v3.zip`.
