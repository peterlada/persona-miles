# Type

Read from the sources on 30 December 2026.

**Must**, **always** and **never**: the source allows no exception. **Prefer** and **may**: taste or an option. Every other line is something you **should** do: clear advice. A "sample" number comes from example code: a starting point, not a limit. The project's own rules come first.

| Key | Source |
| --- | --- |
| ten | https://practicaltypography.com/typography-in-ten-minutes.html |
| rules | https://practicaltypography.com/summary-of-key-rules.html |
| maxims | https://practicaltypography.com/maxims-of-page-layout.html |
| size | https://practicaltypography.com/point-size.html |
| leading | https://practicaltypography.com/line-spacing.html |
| measure | https://practicaltypography.com/line-length.html |
| margins | https://practicaltypography.com/page-margins.html |
| responsive | https://practicaltypography.com/responsive-web-design.html |
| mixing | https://practicaltypography.com/mixing-fonts.html |
| system | https://practicaltypography.com/system-fonts.html |
| bold | https://practicaltypography.com/bold-or-italic.html |
| caps | https://practicaltypography.com/all-caps.html |
| tracking | https://practicaltypography.com/letterspacing.html |
| centred | https://practicaltypography.com/centered-text.html |
| colour | https://practicaltypography.com/color.html |
| headings | https://practicaltypography.com/headings.html |
| tiers | https://practicaltypography.com/hierarchical-headings.html |
| numbers | https://practicaltypography.com/grids-of-numbers.html |
| w-type | https://web.dev/learn/design/typography |
| w-i18n | https://web.dev/learn/design/internationalization |
| w-access | https://web.dev/learn/design/accessibility |

## Start with the body text

- Settle its size, line spacing, line length and face first. Those four decide most of how a page looks. [ten] [maxims]
- Change things by the smallest visible step. When unsure, set both versions and look. [maxims]
- Same role, same look. A visible difference must mean something. [maxims]

## Choosing and pairing faces

- Use a professionally made face, the quickest visible improvement. Avoid novelty and monospaced faces, and most free ones. [ten] [rules]
- Never Arial or Times New Roman by choice. [ten]
- Limited to installed fonts? For body text, Charter, Iowan Old Style, Palatino, Hoefler Text, Avenir and Seravek are among those rated acceptable. Georgia and Cambria are rated doubtful; Verdana, Tahoma and Trebuchet are rejected. One critic's ranking. [system]
- A brand that claims to be different shouldn't speak in a font everyone already has. [system]
- One family can be enough. Most documents can take a second face, few a third, almost none a fourth. [mixing]
- Any two faces may pair if they can be told apart. Serif with sans is not a rule, and a quiet contrast can beat a loud one. [mixing]
- Give each face one fixed job, such as text and headings, or centre and edges. Change face between paragraphs, seldom inside one. [mixing]
- A dependable shortcut: pair faces drawn by the same designer. [mixing]

## Size

- Body on the web: 15–25 px. Body in print: 10–12 pt, and try below 12. Judge by eye, because faces at one nominal size look bigger or smaller. [size]
- Cards and stationery may go down to 6–8 pt. [size]
- Let people's own text setting work: write sizes in `rem` or another relative unit, not `px`. [w-access]
- Go a little larger on larger screens, which usually sit further away. [w-type]

## Fluid type

- Never set `font-size` in `vw` alone: it blocks resizing. Add a relative unit, as in `calc(0.75rem + 1.5vw)`. [w-type]
- Bound it with `clamp()`, with a floor no lower than `1rem`. The sample is `clamp(1rem, 0.75rem + 1.5vw, 2rem)`. [w-type]
- At default settings that sample's ceiling is 32 px, above the 25 px limit for body. Cap body near `1.56rem`; keep higher ceilings for display text. [size] [w-type]
- Prefer smooth scaling to a jump at each breakpoint. [w-type]

## Line length

- Keep average lines between 45 and 90 characters, spaces included, at every width. Quick test: two to three lowercase alphabets fit on a line. [measure] [responsive]
- For long reading, aim for about 66 and stop at 75; in multi-column text, 40–50. (Bringhurst's figures, quoted by the course.) [w-type]
- Cap the text block with `max-inline-size` in relative units, so that it follows the reader's font size. [w-type]
- Indented text should stay within the range too, so keep indents few and small. [measure]

## Spacing

- Line spacing for most text: 120–145% of the size. Write it without a unit, such as `1.35`. [leading]
- When size goes down, bring line spacing and line length down with it. [size]
- Check line spacing with accented text in every language you ship. [w-i18n]
- Separate paragraphs by one means only: a first-line indent of 1–4 times the text size, or 4–10 pt of space. Never both. [rules]
- Always add 5–12% letterspacing (`0.05em`–`0.12em`) to all caps and small caps, above all when small. If another letter would fit in a gap, it is too wide. [tracking]
- Leave lowercase alone at reading sizes. Below 9 pt it may be opened slightly; in headlines it may be tightened. [tracking]
- Kerning stays on, always. [rules]
- Justified text must be hyphenated. [rules]

## Emphasis

- Must: bold or italic, never both at once, and as little of either as possible. [bold]
- In a serif, use italic for light emphasis and bold for strong. In a sans, use bold: most sans italics barely show. [bold]
- Never underline, except perhaps links. [rules]
- All caps: less than one line, for labels, captions and running heads. Never a paragraph. Apply it as styling, so the stored text keeps its normal case. [caps]
- To make a paragraph stand out, use a rule or border, a heading that names its importance, or a larger size. [caps]
- Emphasis by size: go up in half-point steps and stop as soon as it shows. [size]
- In print, small coloured text is weak emphasis. On screen, colour suggests a link, so avoid it on words that can't be clicked. [colour]
- Links should differ from nearby text by more than colour: add an underline or weight. [w-access]
- Printed body text must be black. On screen, dark grey may be more comfortable. Don't use grey in a PDF likely to be printed. [colour]
- Centre only short phrases and titles, breaking the lines by sense. Don't centre a whole block. [centred]

## Headings

- At most three levels; two is better. If you need more, fix the structure first. [headings]
- Show rank first with space above and below, then bold if needed, then a slight size increase. With 12 pt text, try 12.5 or 13 before 14. [headings]
- Doubling the size, as browsers do for `h1`, is never needed for emphasis. [size]
- Avoid italic, underlining, centring and Title Case in headings. Don't set sentence-length headings in caps. [headings]
- Turn hyphenation off in headings, and keep each one with the text it introduces. [headings]
- Indent at two depths at most, however many levels there are. [headings]
- Numbered sections: prefer 1, 1.1, 1.1.1 to Roman numerals or letters. Each number then says where you are. [tiers]
- Mark levels up as real `h1`–`h3` in outline order: screen readers navigate by them. [w-access]

## Lists, tables and numerals

- List markers may take a second face. [mixing]
- Must: in a number column, digits of equal value line up. That needs tabular figures; lining figures are preferred. [numbers]
- Choose alignment by the kind of number. Money: right-aligned, with symbol, separators and cents throughout. Measurements: on the decimal point. Phone numbers: right. Postcodes that may carry a suffix: left. [numbers]
- Don't add zeros to a measurement to tidy the column: they claim precision you don't have. Do write a zero before a decimal below 1. [numbers]
- Thousands separators are optional in prose under 10,000 and required in columns. [numbers]
- Remove needless rules and fills, give cells room, and keep row spacing even. Style column labels last, by eye. [numbers]

## Web fonts

- Serve `woff2`. Every file delays the page, so each must earn its place. [w-type]
- Using many weights or styles? Prefer one variable font: larger than one static file, probably smaller than several. [w-type]
- Preload the files needed first, with `crossorigin` even when you host them. [w-type]
- Choose the late-font behaviour on purpose. `font-display: swap` changes to the web font whenever it arrives; `fallback` keeps the system font once text has been shown. Reduce the jump with `size-adjust`. [w-type]
- The font must contain every character your languages need. [w-i18n]

## Characters

- Curly quotation marks in text; straight marks for feet and inches. Apostrophes point down. [rules]
- Hyphens and dashes are different marks; never build a dash from hyphens. Use the real ellipsis, © and ™ characters. [rules]
- One space between sentences, and never several spaces in a row. Put a non-breaking space after § and ¶. [rules]
- No true small caps in the font? Then use none. [rules]
- Keep ampersands for proper names, mostly. One exclamation mark is plenty in anything over three pages. [rules]

## Print pages

- One-inch side margins are too narrow for a single column on US Letter. At 12 pt, start at 1.5–2 in, then check the character count. [margins]
- Make the bottom margin about 0.25 in deeper than the top, or the block seems to sag. For an asymmetric page, make the sides differ by at least 1 in. [margins]

## Where they disagree

- **Line length.** Butterick allows 90 characters, the course 75. Design to 75, which satisfies both; treat 90 as the failure line. [measure] [w-type]
- **`ch`.** The course says `66ch` wraps at the 66th character. Butterick rejects the unit, since it measures only the zero. Follow him: `ch` may set the cap, but count real characters. [w-type] [responsive]
- **Line spacing.** Course samples use 1.5, 1.65 and even 2. Follow Butterick's 1.2–1.45, which is stated as a rule and compared side by side. Go looser only when accents or a sample you've looked at call for it. [w-type] [leading]
- **Units.** Butterick finds pixels clearest and scales text by `vw`. Follow the course, because readers must be able to resize. Use his pixel range to check the result. [size] [responsive] [w-type]
- **Scales.** The course wants a type scale in the design system; Butterick won't size by ratio. Keep a short, named set of sizes, chosen by eye. [w-type] [headings]
- **System fonts.** Butterick avoids them; the course notes that `system-ui` may bring variable weights with no download. Prefer a chosen face where identity matters, and the system face where speed or a native feel does. [system] [w-type]

## Gaps

- Not in the texts: a contrast ratio, small-caps and figure settings in CSS, vertical rhythm, type for non-Latin scripts, and tight line spacing for large headings.
- Punctuation, kerning, justification and paragraph rules come from Butterick's one-page summary; his full chapters on them weren't in the set.
- Left out: word-processor steps, his complete font ranking and the course's stepped root sizes.
- Our correction: the course's sample puts `font-display` on `body`. It belongs inside `@font-face`.
