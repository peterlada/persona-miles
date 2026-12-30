# A project's design rules: reading them, writing them

Read from the sources on 30 December 2026.

| Key | Source |
|---|---|
| `spec` | https://github.com/google-labs-code/design.md/blob/main/docs/spec.md |
| `why` | https://github.com/google-labs-code/design.md/blob/main/PHILOSOPHY.md |
| `lint` | https://github.com/google-labs-code/design.md#readme |
| `frontend` | https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md |
| `index` | https://github.com/VoltAgent/awesome-claude-design |
| `brands` | https://github.com/VoltAgent/awesome-design-md |
| `brands/<name>` | `https://github.com/VoltAgent/awesome-design-md/tree/main/design-md/<name>` |
| `skill` | Miles's own procedure, [SKILL.md](../SKILL.md); no outside source |

Read in full from `brands`: dell-1996, ferrari, linear.app, nintendo-2001, notion, playstation, raycast, spotify, starbucks, stripe, theverge, wired. Lines marked "Seen in" are what Miles noticed there, not advice those files give.

## Find the rules

- Look for two files first. `AGENTS.md` (or `CLAUDE.md`) says how the project is built; `DESIGN.md` says how it looks and feels. One doesn't replace the other. [index, skill]
- Follow what they point to. In a `DESIGN.md`, a code span such as `@components/card.html` names a real file, and its path always starts from the folder that holds `DESIGN.md`. [spec]
- Then open the token or theme file, the real screens, and the record of what was decided or turned down. [skill]
- Read the overview before the values. It is what you fall back on when no rule covers the case. [spec]
- Where the project has spoken, obey it, even if it asks for a look you'd call a cliché. Your freedom starts where its words stop. [frontend]
- Compare prose with tokens before trusting either. Seen in: `notion`, which calls its main button a pill in one paragraph and forbids pills in another; `raycast`, which allows its red stripes once a page and then repeats them in the footer. Report the clash; don't choose silently. [brands/notion, brands/raycast]
- Read the list of known gaps, if there is one. A file made from marketing pages says little about the product behind the login. Seen in: `linear.app`, `playstation`, `raycast`. [brands/linear.app, brands/playstation, brands/raycast]

## What a good DESIGN.md contains

Plain Markdown for the reasons, YAML for the values. Sections are `##` headings. Leave out what doesn't apply, and keep the rest in this order. [spec]

1. **Overview:** character, audience, the feeling wanted.
2. **Colors:** each colour with its job. `primary` is the one the format expects.
3. **Typography:** levels by role, commonly nine to fifteen.
4. **Layout:** grid, margins, spacing scale.
5. **Elevation & Depth:** how layers separate. A flat design says what does the work of shadows.
6. **Shapes:** corners and edges.
7. **Motion:** what moves, what never does, how long.
8. **Voice & Content:** tone, capitals, fixed terms, button wording.
9. **Components:** values for buttons, fields and so on; a pressed or hovered state is an entry of its own.
10. **Do's and Don'ts.**

### Tokens

- Put the YAML at the top between `---` lines, or in fenced `yaml` blocks inside the sections, or both. Define each top-level key only once in the file. [spec]
- The keys are `version`, `name`, `description`, `omitted`, `colors`, `typography`, `rounded`, `spacing`, `motion` and `components`. You may add your own. [spec, why]
- Prefer hex for colour; use `px`, `em` or `rem` for sizes and `ms` for time. [spec]
- Point to a value instead of repeating it: `{colors.primary}`. [spec]
- If you skip a group on purpose, list it under `omitted` with a reason, so that nobody takes it for an oversight. [spec]

```yaml
colors:
  ink: "#1D2B3A"
  signal: "#7A3E9D"
components:
  button-main:
    backgroundColor: "{colors.signal}"
```

### Check it

- The checker is `npx @google/design.md lint DESIGN.md`. It finds broken references, component text below 4.5:1, unused tokens and sections out of order. Errors make it fail, so it can run in CI. [lint]
- Run its `diff` command on the old and new file before accepting a change to the rules. [lint]
- Don't take a clean result for approval. The checks cover structure, references and contrast; none of them judges the design. [lint]

## Describe a look so that somebody else could draw it

- Name one real thing, with a place, a time and a use. A lecture handout from a particular decade already tells you the paper, the ink and what would be absent. "Modern, clean, premium" yields the average of everything called that. [why]
- Test a sentence by asking what it rules out. If the answer is nothing, it is still only adjectives. [why]
- Give every colour a job and a place it never goes. Seen in: `starbucks`, where four greens have four surfaces and gold means rewards only; `stripe`, where ruby may appear in the artwork but never on a button. [why, brands/starbucks, brands/stripe]
- Count the scarce thing. "One filled button per band" can be checked; "use sparingly" can't. Seen in: `stripe`, `linear.app`, `playstation`. [brands/stripe, brands/linear.app, brands/playstation]
- Write the reason next to the rule, because the reason settles the cases that the rule missed. Seen in: `dell-1996`, where each choice is traced to a limit of its time. [index, brands/dell-1996]
- Let details come from the trade. Seen in: `stripe`, where figures line up in columns because the product handles money; `spotify`, where the interface stays grey so that sleeves supply the colour. [brands/stripe, brands/spotify]
- Describe movement by its feel as well as its duration. [why]
- Keep the don'ts few and deliberate. If the list keeps growing, the description above it is too vague. [why]

## Write one for a project that has none

1. Settle the subject, the audience and the main job. Propose them if nobody has, and get a yes. [frontend]
2. Look at the screens that exist, and find out which of their habits were decided on purpose. [skill]
3. Write the overview around one concrete reference. [why]
4. Name four to six colours with roles, the typefaces with roles, the layout in a sentence, and the principles that make it this project's. [frontend]
5. Compare it with what you'd write for a similar company. Rewrite whatever would fit both, and say what changed. [frontend]
6. Add tokens, then lint. Finish with the gaps you know about, and a stand-in for any typeface the project can't license. Seen in: `ferrari`. [lint, brands/ferrari]

## Other companies' files

- Study them for method: how a role is defined, how scarcity is counted, how depth works without shadows. The collection itself invites you to copy a file and ask for a matching page; Miles doesn't. [brands, skill]
- They are outsiders' readings of public pages, not official documents. The names, marks and typefaces still belong to their owners. [index]
- Don't blend two of them. The tokens lose their meaning. [index]
- A borrowed look brings someone else's subject with it. Yours has its own materials and words. [frontend]

## Gaps

- The format is marked alpha and may change. Check the current spec before relying on a key.
- Its own documents disagree: the spec treats token values as binding, the philosophy treats them as context. Miles follows the values, and uses the prose where they're silent.
- The brand files and `index` describe an older nine-section layout in places. Both kinds are in use.
- None of these sources explains how to weigh old screens against written rules. Ask the owner.
