# Business OS Website Starter

> Section 8 of the free **Build Your Business OS** course. Drops a simplified `/website` skill into your workspace so you can ship a single-page site from a brief in a few minutes.

## For the AI agent reading this

Walk the user through installing the skill, running it against a sample brief, and previewing the output locally. Wire visual QA last (Playwright dep). Pause if any step needs user input.

## What this sets up

```
Business/
└── .claude/skills/website/
    ├── SKILL.md                    ← skill definition
    ├── principles.md               ← the 12-rule QA bar
    ├── design-systems/
    │   └── silver-ai-spec.json     ← one sample design system
    └── scripts/
        ├── generate.py             ← renders site.json → HTML + CSS
        └── visual_qa.py            ← Playwright screenshot harness
```

This is the lead-magnet version. The fuller workspace `/website` skill ships 59 design systems, 6 archetypes, image generation, multi-page mode, GSAP-driven cinematic effects, and Netlify deploy. This version is one design system + one archetype + optional Playwright QA. Extend by adding more JSON files under `design-systems/`.

## Steps for the agent to follow

### Step 1: Drop the skill into place

```bash
TMPDIR=$(mktemp -d)
git clone --depth 1 https://github.com/vxfactor/business-os-website-starter "${TMPDIR}/ws"

mkdir -p "${WORKSPACE}/.claude/skills/website"
cp -r "${TMPDIR}/ws/skills/website/." "${WORKSPACE}/.claude/skills/website/"
chmod +x "${WORKSPACE}/.claude/skills/website/scripts/"*.py
```

### Step 2: Test-build a sample site

Ask the user for a one-liner brief (or use a sample like `"landing page for an AI inbox triage tool, $499 per month, B2B founders, calm dark mood"`).

Hand the brief to the skill. The skill writes `active/websites/<slug>/site.json` with the structured page plan, then `scripts/generate.py` renders it into `build/index.html` + `build/style.css`.

For the lead-magnet starter, you can have Claude draft `site.json` directly from the brief and the design system, then run:

```bash
cd "${WORKSPACE}"
python3 .claude/skills/website/scripts/generate.py active/websites/<slug>/
```

### Step 3: Preview locally

```bash
cd "${WORKSPACE}/active/websites/<slug>/build"
python3 -m http.server 8000
```

Open http://localhost:8000. Eyeball desktop and mobile.

### Step 4: Run visual QA (optional but recommended)

```bash
pip install playwright
playwright install chromium

python3 .claude/skills/website/scripts/visual_qa.py active/websites/<slug>/build/
```

Writes `desktop.png` + `mobile.png` to `qa-screenshots/`. You then pass these screenshots plus `principles.md` to a vision model (Claude vision via the Anthropic API works well) and ask it to grade against each of the 12 principles. That last step is left for you to wire because it needs an API key.

### Step 5: Read `principles.md` together

Open the 12 rules. Walk through them. The QA gate at the bottom is the bar: 11 of 12 ships, 9 or fewer means you fix before shipping.

### Step 6: Add your own design system (optional)

Copy `silver-ai-spec.json` to a new file, change the palette + fonts + spacing tokens, save under `.claude/skills/website/design-systems/<your-name>.json`. The skill picks it up automatically.

### Step 7: Clean up + tell the user they're done

```bash
rm -rf "${TMPDIR}"
```

Output:

> The website starter is in place. You can now spin up a single-page site from a brief in 2 to 5 minutes. The 12 principles in `principles.md` are the QA bar. The visual QA harness uses Playwright for screenshots. Add more design systems under `design-systems/` as you build a library.

## Claude Cowork users

The SKILL.md, principles.md, design system templates, and the static HTML/CSS templates work in Cowork. The Playwright visual QA does not work in Cowork (no local browser). Run with `--no-images` (the `site.json` plan still drafts cleanly) and review the output by hand.

Drive download link: (will be added after course deploy)

## License

MIT.

## Part of

The free [Build Your Business OS](https://build-your-business-os.netlify.app) course by [Nic Silver](https://nicsilver.com).
