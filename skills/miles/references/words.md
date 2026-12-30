# Words: writing and checking the copy in a design

Read from the source on 30 December 2026.

| Key | Source |
|---|---|
| `skill` | https://github.com/conorbronsdon/avoid-ai-writing/blob/main/SKILL.md |
| `patterns` | https://github.com/conorbronsdon/avoid-ai-writing/blob/main/references/patterns.md |
| `fp` | https://github.com/conorbronsdon/avoid-ai-writing/blob/main/evals/fp-by-rule/2026-11-29/README.md |

The source is a guide for editing prose. Lines marked *On screen* are Miles's own step from it to an interface.

## Write it well the first time

- Start from facts the project has supplied: what it does, for whom, with which numbers. If a fact is missing, ask or leave a visible gap. [skill]
- Match the voice already there, rough edges included. Read existing copy before writing any. [skill, patterns]
- Say "is" and "has" unless another verb adds something. [patterns]
- Pick one name for each thing and repeat it. *On screen:* the button, the page it opens and the message afterwards use the same word. [patterns]
- Name who acts when that helps the reader. *On screen:* an error says what failed and what to do next, and doesn't guess at a cause. [patterns]
- *On screen:* a headline states what the product does; a button names its action; an empty state says what will appear here and how to begin. [skill]
- In a pitch or DESIGN.md, choose the literal phrase over the figure of speech, and define any term you coin. [patterns]

## The strongest tells, and what to do instead

### Words

| Tell | Do this instead |
|---|---|
| seamless, robust, cutting-edge, comprehensive, game-changing, vibrant | Name the property, or cut; technical senses may stay [patterns] |
| Two or more together: elevate, empower, streamline, unleash, harness | Use the ordinary verb: improve, let, simplify [patterns] |
| dependable, clearer, practical, steady | Give the record: uptime, minutes, number of steps [patterns] |
| "real", "true" or "genuine" before an abstract noun | Drop it, unless the text names the false version [patterns] |

- Against web articles from before ChatGPT, "dependable" was 59 times as frequent in GPT-6 Astra and 23 times in Claude Opus 5.5; "clearer" 43 and 14 times. One alone is no finding. [patterns]

### Sentence shapes

- **A denial, then the reveal** ("It's not a tool, it's…"). Keep the positive half. Six of seven models used the wider family more than people did: 0.22 to 1.10 against 0.17 per 1,000 characters. [patterns]
- **"Less like a… and more like a…"** Say what changed. It appeared 125 times in 10,000 Claude Opus 5 articles and once in 10,000 human ones. [patterns]
- **A benefit that denies its cost** ("without sacrificing quality"). Explain how the cost is avoided, or stop earlier. That phrase ran at 4.3 to 7.8 times the human rate in three model families. [patterns]
- **A tail that explains the importance** ("…, highlighting our commitment"). End at the fact. GPT-4o used participle clauses of every kind at 5.3 times the human rate. [patterns]
- **"Whether you're X or Y", "Meet Product".** Choose the reader; say what it is. [patterns]

### Structure

- Five or more short bullets that only pair an adjective with a noun assert nothing. Give each a verb and a checkable detail. Real inventories may stay bare. [patterns]
- A threesome needs three real items. *On screen:* the same goes for three equal cards. [patterns]
- A line under a heading that repeats the heading should go. So should headings such as "Overview" or "Key points". [patterns]
- A closing section that says the future is bright can be cut. *On screen:* finish on the action. [patterns]

### Punctuation and formatting

- In marketing copy, look at every em dash and use a comma, colon or full stop where it works. In long text, act on clusters only. [patterns]
- Use sentence case for subheadings, no emoji in headings, and one bold phrase per major section at most. [patterns]
- Remove leftover placeholders, chat citation codes and tracking tags such as `utm_source=chatgpt.com`. These are bugs. [patterns]

### Tone

- Cut helper talk: "Great question!", "Feel free to reach out", "Let's dive in". [patterns]
- Cut teasers ("The best part?") and staged candour ("To be fully transparent"). [patterns]
- "Experts agree" needs a name, a source or removal. *On screen:* so does "trusted by leaders". [patterns]
- Don't cure flat copy with invented warmth, slang or chopped fragments. That is another costume. [skill]

## Weak tells, often wrongly flagged

The audit compared 903 human paragraphs with 775 from models of 2024 or earlier. Only the last row told them apart in the expected direction. [fp]

| Tell | Human | Machine | So |
|---|---|---|---|
| Em dash | 13.5% | 1.3% | A matter of style, never proof [fp] |
| Famous words such as "delve" | 4.0% | 3.9% | Replace them because readers react [fp, patterns] |
| "Moreover" and other transitions | 2.9% | 2.8% | Cut only if empty [fp] |
| Hollow intensifiers | 1.4% | 1.3% | Cut for clarity [fp] |
| Filler phrases | 0.9% | 5.7% | Worth hunting, though mostly seen in 2022 ChatGPT [fp] |

- Stacked hyphenated modifiers were commoner in human text: 53.1 per million words against 32 to 43. [patterns]
- One contrast that corrects a real misunderstanding is good writing. So is a repeated exact term. [patterns]
- Short fragments suit terse registers. *On screen:* "No results" is a fine label, and "Enter password" is an instruction, not a launch line. [patterns]
- Never use tells to judge who wrote something. Seven detectors wrongly flagged, on average, over 60% of 91 essays by non-native writers. [skill]

## Never change

- Facts, numbers, units, names, dates and links. [skill]
- Quotations and credited passages: report a problem, leave the words. *On screen:* that includes testimonials. [skill]
- "Not", "may", "up to", "if": negations, limits and conditions are part of the claim. [skill]
- Contract clauses, disclosures of interest and parallel safety instructions, however stiff. *On screen:* send wishes to whoever owns the text. [patterns]
- The project's own voice and house style. A tic its people chose is theirs. [skill]
- Copy that already works. [skill]

## Check a page in two minutes

The order is Miles's; the tests come from the source.

1. Search for brackets, dummy dates and leaked codes. [patterns]
2. Read only the headlines and buttons. Could a competitor use them unchanged? Then they're templates. [patterns]
3. Point at each claim and ask where it comes from. No source: flag it, don't fill it. [skill]
4. Look for a repeated shape: contrasts, threes, matching bullets. Fix the shape, not the words. [patterns]
5. Delete each supporting sentence. If nothing is lost, leave it out. [patterns]
6. Follow one object through the screens and check that its name holds. [patterns]
7. Compare with the original: same facts, same limits, nothing added. [skill]

## Gaps

- Nothing here was measured on interfaces, and the audit had no social posts or emails. Launch-copy rules such as "Meet Product" never fired in it, so they rest on judgment. [fp]
- The "times as often" figures come mainly from one industry study of web articles, not peer reviewed; the 5.3 is from a reviewed paper. All will age. [patterns]
- The rules are for English only. [skill]
- The source says little about button labels, errors or empty states, and nothing about text length, translation or screen readers. See `usable.md` and `screens.md`.
