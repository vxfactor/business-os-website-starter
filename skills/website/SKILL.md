---
name: website
description: Generate a single high-quality landing page from a brief, using a brand design system and a small set of archetypes. Builds locally, previews via http.server, optional Netlify deploy. Trigger phrases include "build a website", "spin up a landing page", "make a website for".
argument-hint: <brief> [--system <name>] [--no-images] [--deploy]
allowed-tools: Bash, Read, Write, Edit, Glob, Grep
business-tier: relevant
domain: web
portability: client-safe
---

# Website (lead-magnet starter)

Build a single-page static site from a brief + design system + optional hero image. Lives at `active/websites/<slug>/`. Builds in 2 to 5 minutes depending on whether image gen is on.

This is the lead-magnet version of a fuller workspace skill. It ships one design system (the included sample spec) and one page archetype. The principles + visual QA harness are the load-bearing pieces. Once you have this working, you can extend it by adding more design systems under `design-systems/` and more archetypes under `archetypes/`.

## Arguments

- `$ARGUMENTS`: free-form brief. Example: `"landing page for an AI inbox triage tool, $499/mo, B2B founders, calm dark mood"`.
- `--system <name>`: defaults to `silver-ai-spec`. Add new systems under `design-systems/` to pick from.
- `--no-images`: skip image gen (faster iteration).
- `--deploy`: push to GitHub + Netlify after the build.

## Output

```
active/websites/<slug>/
├── site.json           ← structured page plan (copy, sections, images)
├── build/              ← final HTML + CSS + assets
│   ├── index.html
│   ├── assets/
│   └── style.css
└── qa-report.md        ← visual QA findings (Phase 5)
```

## Phases

### Phase 1: Brief

Parse `$ARGUMENTS` into a structured brief: product, audience, mood, primary CTA. If anything is missing, ask one clarifying question. Stop and wait if necessary.

### Phase 2: Plan the page

Write `active/websites/<slug>/site.json`. Required sections in order:

1. `hero`: headline + sub + primary CTA + hero image slot.
2. `value_proof`. 3 short cards or one paragraph.
3. `social_proof`: testimonial or stat (skip if no input).
4. `how_it_works`. 3 to 5 steps.
5. `cta_band`: bold reminder of the CTA.
6. `footer`: minimal, no nav, just one line + the CTA link.

Copy follows `principles.md` (especially the headline rules) and the brand voice if `.claude/context/brand-voice.md` exists.

### Phase 3: Generate images (skip if `--no-images`)

For each image slot in `site.json` (typically just the hero), generate a prompt block per `BRAND.md` + image_style sentence, call your image model, save to `build/assets/`.

If `BRAND.md` does not exist (Section 7 not run), use a neutral cream + warm gray placeholder palette.

### Phase 4: Assemble HTML + CSS

Read the chosen design system spec from `design-systems/<system>.json`. Pull tokens (palette, fonts, spacing, radius). Render `build/index.html` and `build/style.css` from the templates in `templates/`.

### Phase 5: Visual QA

Run `scripts/visual_qa.py build/` to capture a screenshot and pass it to a vision model with `principles.md` attached. The model returns a pass / fail per principle. Write the findings to `qa-report.md`.

Fix critical fails before declaring the build done. Cosmetic fails get flagged but do not block.

### Phase 6: Preview

```bash
cd active/websites/<slug>/build && python3 -m http.server 8000
```

Open http://localhost:8000 in a browser. Eyeball desktop and mobile. Edit `site.json` or `style.css` if needed, re-run Phase 4.

### Phase 7: Deploy (optional, `--deploy`)

```bash
cd active/websites/<slug>/build
git init && git add . && git commit -m "Initial build"
gh repo create <user>/<slug> --public --source=. --push
netlify deploy --prod --dir=.
```

Set a custom subdomain via `netlify sites:update --name <subdomain>`.

## Principles

Read `principles.md` before drafting any copy. The 12 rules in there are the bar. Reject your own draft if it does not meet at least 9 of them.

## Cowork compatibility

The SKILL.md, principles, design system templates, and HTML template work in Cowork. The image generation script that calls an external model does not work in Cowork (no API calls). For Cowork, run with `--no-images` and add hero images by hand in the Cowork sandbox.
