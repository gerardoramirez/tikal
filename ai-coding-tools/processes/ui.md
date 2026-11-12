# UI

Open this file when building or reviewing a user interface. Leave it closed for ordinary code, comments, commit messages, and these process files.

Interface copy follows `processes/prose.md`. This file is the visual decisions. A stock pattern with no choice behind it reads as generated. The same pattern, chosen on purpose and coherent with the rest of the page, reads as craft.

## Layout

- Don't lay features out as a row of identical cards, each with an icon, a bold subheader, and a two-line blurb. Use a ledger, a table, prose, or an asymmetric layout. A logo row or a plain row of text badges is fine.
- Don't scatter fully rounded chips ("New", "Beta", "AI-Powered") across the page. One chip can be a choice. A page of them is a pattern.
- Don't float an announcement capsule over the hero ("Now in public beta").
- Don't set a tiny all-caps label, with a leading dot and a trailing rule, above a heading, and don't repeat that label on every section. Use a heading, prose, or nothing.
- Don't stamp the stock sequence: hero, logo strip, Features, How It Works, Testimonials, three-tier Pricing, FAQ, a closing banner, footer. Reorder or drop sections, and name them for this product.
- If deleting a section changes nothing, cut it.
- Don't repeat a tiny label, an oversized headline, and a two-line blurb on every section.
- Don't give every idea its own headline, card, banner, or stat. Some things should be prose.
- The hero has to match what the sections deliver.
- Name the action. Skip the stock pair "Get Started" beside "Learn More", along with Start Free, Book a Demo, Try It Now, and Join the Waitlist, when those labels aren't the real action.

## Copy

- Follow `processes/prose.md` for hero text, headings, cards, buttons, empty states, pricing, and onboarding.
- Don't use 3-to-6-word headlines and sentence fragments as the layout.
- Don't drop a slogan between sections ("Built differently.", "Work smarter.").
- Don't ask a rhetorical question in the hero. State the answer.
- Skip a line that sounds deeper than the product ("The future of X is already here.").
- In interface copy, also skip shape, reshape, quietly, silently, and "real" used as an intensifier. Say what the thing does.
- Use more specific prose than headlines. "Built for you" and "Everything you need" name nothing.
- Three blurbs, three stats, or three quotes in the same cadence is the card grid in sentence form. Use the real count.

## Styling

- A large blue-to-purple wash, or headline text clipped to that gradient, is the default decoration. Use a gradient when you have a reason.
- Indigo and violet are the default accent. Emerald and amber on cream are the next defaults. Pick a color for a reason.
- A glow or a frosted-glass panel needs a reason. Otherwise leave it out.
- Don't ship Inter, Geist, or Space Grotesk as the page font. Don't leave the shadcn scaffold untouched: lucide icons, `text-muted-foreground`, and the stock button classes. Don't drop one italic serif word into a sans headline to warm it up.
- Don't repeat a colored left or top border on plain cards.
- Don't use emoji as icons, nav items, or bullets.
- Number a section only when the order is a real sequence. A decorative 01 / 02 / 03 on a feature list is filler.
- Don't hide every section until it scrolls into view.
- Write the footer yourself. "Built with ❤️" ships with the template.

## Imagery

- Don't use a waxy, oversaturated, isometric render.
- Don't use an image whose lettering is almost-words.
- Don't use an image with melted edges, wrong hands, or decoration that trails into noise.
- Keep one illustration style on the page.
- Write alt text that says what the image shows. "hero image" and "screenshot" don't.
- Don't fake a product screenshot. Placeholder numbers, impossible metrics, and charts that don't add up are a tell.
- Don't invent testimonials. A tidy set of five-star quotes, initial avatars, and one persona per region is a tell, and so are the names Sarah Chen and Mike Tanaka. Use real quotes or none.
- Don't invent a press strip or a user-count badge you can't support.

## Scaffolding

- Don't deploy on lovable.app, bolt.host, v0.dev, base44.app, or created.app.
- Strip `gptengineer.js`, `lovable-uploads/`, a default builder social image, "Edit with Lovable", "Built with Bolt", "Built with v0", and a builder name in the generator meta tag.
- Remove `lovable-tagger` from the dependencies and from the Vite config.
- Replace a favicon that still points at `/vite.svg`, or that is still the builder's icon.
- A site with pricing, signup, or a purchase flow needs real Terms and Privacy pages. Fill them in. Replace "[Company Name]" and "[insert date]".

## Check

Run this on the files you are shipping:

```bash
python3 ai-coding-tools/scripts/check_ui.py src/pages/index.astro
```

It prints `path:line: rule: snippet` for builder fingerprints, the scaffold favicon, Inter / Geist / Space Grotesk, an indigo, violet, or purple gradient stop, the "Now in public beta" capsule, the stock call-to-action pair when both labels are in the file, the placeholder legal tokens, and the names Sarah Chen and Mike Tanaka. It doesn't judge layout, imagery, or whether a color was a real choice. Fix the hits, then look at the page. It doesn't edit the file, and nothing registers it as a hook.
