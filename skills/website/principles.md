# Website Principles

The bar every website built by this skill has to clear. 12 rules, ordered from "you will fail QA if you break these" to "this is how you go from acceptable to good".

The principles are skim-first. Read once. Re-read before shipping.

---

## 1. Lead with the payoff, not the setup

Hero headline answers the visitor's first question: "what is this and what does it do for me?" Within 6 to 12 words. No "Welcome to our product." No "Introducing the new way to."

## 2. One promise per page

The hero makes one promise. Every section underneath proves it. If you have three promises, you have three pages, or you have a homepage that needs a rewrite.

## 3. No buzzwords

Banned at the source level (rejected before render): leverage, optimize, comprehensive, cutting-edge, innovative, strategic, synergy, robust, scalable, holistic, paradigm, game-changer, world-class, next-generation.

## 4. Short paragraphs, scannable headers

Max 3 sentences per paragraph. Every section starts with a header that states the section's claim. Visitors who skim should be able to read only the headers and still know what the page is about.

## 5. No em-dashes

Anywhere. Periods, commas, colons, or parentheses instead. Workspace-wide rule, not specific to websites. Pre-ship grep:

```bash
python3 -c "import sys; print(open(sys.argv[1]).read().count(chr(0x2014)))" build/index.html  # must print 0
```

## 6. Concrete nouns

Specifics over abstractions. "Stripe webhook" not "integration layer". "9am Pacific" not "scheduled time". Numbers beat adjectives. Names beat categories.

## 7. CTA in plain language

Buttons say what happens next: `Start a trial`, `Book a 15-minute call`, `Get the audit`. Never `Submit`, `Click here`, `Learn more`. The CTA should make sense out of context.

## 8. Hero image earns its space

If the hero image is generic stock photo, glassy 3D, or a screenshot of the UI nobody can read, it is dead weight. Either a real photo of the team / product in use, a custom illustration, or an editorial AI-generated visual that fits `BRAND.md` style. Otherwise no image at all.

## 9. Trust signals are real

If you list customer logos, they have to be real customers. If you quote testimonials, they have to be real. If you have neither, do not invent them. A blank "social proof" section is fine. A fake one is poison.

## 10. Mobile is the primary view

Most visitors land on a phone. Design mobile-first, scale up. Buttons big enough for thumbs. No 4-column grids that wrap weirdly on a 390px screen. Visual QA captures both viewports.

## 11. Page weight under 1MB total

Includes everything: HTML, CSS, hero image, fonts, scripts. Hero image: WebP, max 200KB. Fonts: max 2 families. Scripts: avoid unless they earn a measurable bump.

## 12. CTA contrast

The primary CTA color contrasts ≥4.5:1 against its background (WCAG AA). Run a quick contrast check before shipping. Coral on cream often fails. Espresso on cream passes.

---

## QA gate

Before declaring a build done, run through this checklist:

- [ ] Hero headline reads the payoff inside 12 words.
- [ ] One promise. Every section proves it.
- [ ] No banned words. Grep clean.
- [ ] No em-dashes. Grep clean.
- [ ] All paragraphs are 3 sentences or fewer.
- [ ] Every section has a header that states its claim.
- [ ] CTAs say what happens.
- [ ] Hero image either earns its space or is removed.
- [ ] Trust signals are real or absent.
- [ ] Mobile screenshot looks intentional, not broken.
- [ ] Page weight under 1MB.
- [ ] Primary CTA color contrasts at ≥4.5:1 against background.

If you check 11 of 12, ship. If you check 9 or fewer, fix before shipping.
