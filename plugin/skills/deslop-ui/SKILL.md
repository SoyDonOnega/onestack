---
name: deslop-ui
description: Only when the user types /deslop-ui or asks for the deslop-ui skill by name, never on your own initiative. Remove AI slop from UI and keep it out. Use when building, designing, restyling, reviewing, or cleaning up any user interface, including pages, components, forms, tables, charts, and UI copy, or when asked to "deslop" a screen.
---

# Deslop UI

Apply these rules to every UI you build or change. To clean up an existing screen, check it against each section, show the before and after canvas, wait for the user's OK, then fix each violation and delete more. Fix only what you can point to. If the screen is already fine, say so and change nothing.

If the project's own design rules conflict with these, follow the project.

## Before and after canvas

Before changing any existing screen, show the user a canvas with the before and the after. Do not edit a project file until they approve it, even for a small change or when another skill or request says to build straight away. A new screen has no before, so it needs no canvas.

1. **List the screens** the change touches, including sibling pages that share the component.
2. **Build one canvas for all of them:** a single self-contained HTML file in the temp folder, outside the project. Never make one file per screen.
   - One section per screen, stacked vertically in the order the user meets them, with the screen's name as its heading.
   - In each section, the before on the left and the after on the right, labeled, at the same scale and with the same data. If they are too wide to read side by side, put the after below the before.
   - Under each pair, a short list of what changes and why. Include anything you remove.
3. **Before:** a real screenshot of the current screen, embedded in the file. If the app cannot run, build a faithful replica from the code and label it as a replica.
4. **After:** the same screen with the fixes applied, built in the canvas with the project's own styles, components and copy. Show the full screen, not only the part that changes, and nothing the real code could not do.
5. **Check it, then show it:** serve the folder on `127.0.0.1`, open it in the built-in browser if there is one, check that every screen renders and is readable, then give the link. Never publish it: screenshots can hold private data.
6. **Wait.** Ask which screens to apply. If the user asks for adjustments, update the same canvas and ask again.
7. **Apply only what was approved.** Compare the finished screens with the canvas and say where they differ. If a new visible change comes up while coding, add it to the canvas and ask first.

## Text

- Delete any text the user doesn't need in order to act. Don't over-explain, especially with sublabels.
- Use words customers understand, with one term per concept on every surface. Don't leak codebase details or tech jargon into the UI unless the tech jargon is important to the product.
- Put helpful but secondary explanations in tooltips, not directly on the page as sublabels or walls of text.
- Show each fact once per page.
- HTML inputs only need 1 label. Don't add a sublabel except to display an error or to give help the user needs to fill the field correctly, such as a format, a unit or a legal condition. Keep that help visible, not in a tooltip.
- Write plain, literal copy. No slogans, cute headings, or "X, not Y" phrasing.
- Delete filler such as "seamlessly", "effortless", "unlock", "supercharge" and "elevate", and its equivalents in the language of the interface.
- An error says what failed and how to fix it.
- Buttons name the exact action ("Create X", not "Submit").
- No eyebrow labels, zero-padded numbering ("01", "02"), or all caps.
- Never join words with separator characters (`word · word`, `a | b`). Use a layout that fits the content.
- Don't use decorative or unusual characters such as `¶` or `§` in headings or lists.
- Don't invent placeholder metrics or stats such as "6,545+ happy customers" or "7x faster". Show real data or the actual product UI.
- Use one format for dates, amounts and units across the product.

## Less UI

- Be as minimal as reasonably possible. A page shouldn't feel busy or overwhelm the user.
- Delete low-value data: unnecessary counts or timestamps, KPI tiles, and share bars, unless the user can act on them.
- Use the fewest borders possible, and never nest them.
- Never use a colored left border as an accent.
- Use a badge only for an exception the user must notice, never for the default case or plain metadata.
- Use color only for meaning. Build hierarchy with type size and weight first.
- No glows, gradients, pulsing dots, or decorative icons.
- Never use sparkle icons (such as `IconSparkles`). Pick an icon that matches the meaning.
- Don't use emojis (such as 💸, 🔥, or ⚙️) as UI or navigation icons. Use a consistent icon set.
- Never draw fake photos with SVG or gradients. Use real images or a plain placeholder.
- Hide a section that doesn't apply. Show an empty state with a CTA only when the user can add the missing data. If the empty state is valuable to nudge users to use a feature or upsell, it's fine to leave it.
- An empty state says what the user will get from the feature.
- Upsell, cross-sell, and promotional UI is an exception: it can use color, repeat a CTA, and show before the user can act on it. Don't hide locked features.

## Layout

- Use the proximity principle in all designs: related items sit close together, and larger gaps between groups give the page visual breaks.
- Put each control next to the thing it changes.
- Keep the main content above the fold on a 14-inch laptop, and check narrow widths.
- Give each view one dominant element.
- Use the project's shared page container if it has one. Inside it, use the available width before wrapping or truncating, and don't add extra max widths to text. Short forms and standalone cards may cap their width.
- Put padding on the parent instead of on each child.
- Pick one alignment per section.
- Align items exactly, and give sibling controls the same size.
- Keep the same content width across sibling pages and tabs.
- Use the project's spacing scale, and flag one-off values.
- Right-align numeric columns, and use tabular figures.
- Hide or style default OS scrollbars on inner lists and containers.
- No layout shift: reserve space for loading, hover, and selected states, and never change font weight on selection.

## Behavior

- Make the full row clickable, with a cue that is visible before hover. Highlight it on hover and on keyboard focus.
- Show a summary first, and cap long lists with "Show more".
- Use one skeleton that matches the final layout. Never chain skeletons or flash an empty state while loading.
- Use one filled primary button per view.
- Never nest modals. Find or propose a different mechanism.
- No toast for a change the user can already see. Failures must still show.
- No fade-in on scroll.
- Keep tabs and filters in the URL so views are shareable and survive a refresh.

## Consistency

- Reuse the existing component, and apply each change to all sibling pages.
- Keep pages simple but not bland, with one strong visual anchor.
- Use 3 or 4 font sizes per view. Build the rest of the hierarchy with weight.
- Show logos instead of words whenever possible for brands, dependencies, and integrations.
- Use monospace only for literal machine text (code, commands, IDs). Dropdown and menu options use the body font.
- Draw charts with straight lines and square marks. Always show isolated points.

## Accessibility

- Cleaning up must not make the screen harder to use. Keep text contrast, visible focus, keyboard access and reduced motion.
- Give an accessible name to every logo, icon or control that has no visible text.
- Never remove a label, a warning or legal text only because it looks like clutter. Ask first.

## Process

- Before designing a new screen, check how 2 or 3 real apps solve it.
- For a large redesign, draw about 3 structurally different options in a design tool (Paper, Figma, Subframe) if one is available, then wait for a choice before coding.
- If there are any helpful design MCPs installed, then use those to do product research.
- Critique your own screen, then delete more, before showing it. For an existing screen, do this on the after in the canvas.
- When removing UI, clean up any obsolete plumbing and zombie code.
