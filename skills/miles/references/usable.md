# Usable by everyone: minimums, perception and restraint

Read from the sources on 30 December 2026.

| Key | Source |
|---|---|
| `wcag` | https://www.w3.org/TR/WCAG22/ |
| `learn/<page>` | `https://web.dev/learn/accessibility/<page>`, for example https://web.dev/learn/accessibility/focus |
| `law/<page>` | `https://lawsofux.com/<page>/`, for example https://lawsofux.com/hicks-law/ |
| `nng` | https://www.nngroup.com/articles/ten-usability-heuristics/ |
| `govuk` | https://www.gov.uk/guidance/government-design-principles |
| `inclusive` | https://inclusivedesignprinciples.info/ |
| `rams` | https://www.vitsoe.com/gb/about/good-design |

After `wcag` come the criterion number and its level. "Must" marks level A and AA. "Should" and "prefer" mark everything else, including AAA.

## 1. Measurable minimums

Sizes are in CSS pixels. Every layout of a page counts, phone and desktop alike, and so does every step of a process: one failing step fails the whole checkout. [wcag 5.2]

### Colour and contrast

- Text must reach 4.5:1 against its background. Large text must reach 3:1; large means 18 pt (24 px) and up, or bold from 14 pt (about 18.5 px). Disabled controls, pure decoration and logos are exempt. [wcag 1.4.3 AA; learn/color-contrast]
- The marks that identify a control or its state must reach 3:1 against the colours next to them, and so must the parts of an icon or chart needed to read it. Disabled controls and unstyled browser controls are exempt. [wcag 1.4.11 AA]
- Colour must never be the only sign of a meaning, an action or a state. [wcag 1.4.1 A]
- Instructions must not depend only on shape, colour, size, place or sound. [wcag 1.3.3 A]
- For long reading, prefer 7:1, or 4.5:1 for large text. [wcag 1.4.6 AAA]

### Text and layout

- Text must enlarge to 200% with nothing lost. [wcag 1.4.4 AA]
- A page must work at 320 px wide without sideways scrolling, which is what a 1280 px window shows at 400% zoom. Content that scrolls sideways by design gets a height of 256 px instead. Maps, data tables, games and similar parts may scroll both ways. [wcag 1.4.10 AA]
- The layout must survive a reader's own spacing: line height 1.5 times the font size, paragraph gaps 2 times, letters 0.12 and words 0.16. Leave room for these values; you needn't use them. [wcag 1.4.12 AA]
- Words must be real text, not pictures of text, unless the exact look is essential, as in a logo. [wcag 1.4.5 AA]
- Portrait and landscape must both work, unless one is essential. [wcag 1.3.4 AA]
- Pictures that carry meaning must have a text alternative; decorative ones must be hidden from screen readers. [wcag 1.1.1 A]
- Video with sound must have captions, recorded (A) or live (AA). Recorded video must also have audio description where the soundtrack leaves out what matters on screen. [wcag 1.2.2 A, 1.2.4 AA, 1.2.5 AA]

### Pointer and touch

- Targets must be at least 24 by 24 px. A smaller one passes if a 24 px circle centred on it touches no other target, nor the circle of another small one. Links within a sentence, controls with an equivalent on the page, browser-sized controls and essential cases are exempt. [wcag 2.5.8 AA]
- Prefer 44 by 44 px. [wcag 2.5.5 AAA]
- Anything done by dragging must also work with plain clicks or taps, unless dragging is essential. [wcag 2.5.7 AA]
- Pinches, multi-finger gestures and drawn paths must have a one-pointer alternative without a path. [wcag 2.5.1 A]
- Pressing down must not commit an action, unless that is essential: act on release, and let people slide away or undo. [wcag 2.5.2 A]
- Shaking or tilting must have an on-screen equivalent and an off switch, unless essential. [wcag 2.5.4 A]

### Keyboard and focus

- Everything must work from a keyboard, unless the path of the movement itself matters, and focus must never get stuck. [wcag 2.1.1 A, 2.1.2 A]
- Keyboard focus must be visible, and must move in an order that makes sense. [wcag 2.4.7 AA, 2.4.3 A]
- A sticky header, banner or chat bubble must not completely cover the focused item; it should cover none of it. [wcag 2.4.11 AA, 2.4.12 AAA]
- A focus mark should cover at least the area of a 2 px outline round the control, and differ by 3:1 from the same pixels unfocused. [wcag 2.4.13 AAA]
- Tooltips and hover panels must close without moving the pointer, stay open while the pointer is over them, and remain until dismissed or out of date. [wcag 1.4.13 AA]
- One-key shortcuts must be removable, remappable, or limited to the focused control. [wcag 2.1.4 A]
- Repeated blocks, such as a menu, must be skippable. [wcag 2.4.1 A]

### Motion, sound and time

- Movement that starts by itself, runs beyond 5 seconds and sits beside other content must have pause, stop or hide, unless it is essential. Self-updating content must too, or must let people set how often it updates; it gets no 5-second allowance. [wcag 2.2.2 A]
- Nothing must flash above three times in a second, unless it is small or faint enough to fall under the standard's flash thresholds. [wcag 2.3.1 A]
- Sound that plays by itself for over 3 seconds must have a stop or its own volume control. [wcag 1.4.2 A]
- A time limit must be removable, or adjustable to ten times its length, or extendable: a warning, 20 seconds to respond with one simple action, at least ten times over. Live events, essential limits and limits over 20 hours are exempt. [wcag 2.2.1 A]
- Movement triggered by interaction should have an off switch. [wcag 2.3.3 AAA]
- If idling can lose work, the design should say how long people have, or keep the data for over 20 hours. [wcag 2.2.6 AAA]

### Forms, errors and sign-in

- Fields must have labels or instructions, and personal fields must declare their purpose in code so that autofill works. [wcag 3.3.2 A, 1.3.5 AA]
- An error must name the field and explain the problem in text, and suggest a fix when one is known and safe to give. [wcag 3.3.1 A, 3.3.3 AA]
- Legal and financial steps, changes to or deletion of people's data, and test answers must be reversible, or checked for mistakes that people can then correct, or reviewable before they are final. [wcag 3.3.4 AA]
- Details already given in a process must be filled in or offered, unless retyping is essential, protects security, or the old answer has expired. [wcag 3.3.7 A]
- Signing in must not hinge on memory, transcription or puzzles without another way or some help. Allowing paste and password managers counts as help. [wcag 3.3.8 AA]
- Focusing a field must not move people elsewhere. Changing one must not either, unless they were told first. [wcag 3.2.1 A, 3.2.2 A]
- Results, progress and errors that appear without taking focus must be announced to screen readers. [wcag 4.1.3 AA]

### Finding the way

- Help, such as contact details, chat or an FAQ, must keep the same place in the order of every page that repeats it. [wcag 3.2.6 A]
- Repeated navigation must keep its order, and the same function must keep the same name. [wcag 3.2.3 AA, 3.2.4 AA]
- Titles, headings, labels and links must say what they are for. [wcag 2.4.2 A, 2.4.6 AA, 2.4.4 A]
- Structure that is visible must exist in the code too, and a control's visible label must be part of its accessible name. [wcag 1.3.1 A, 2.5.3 A]

## 2. In practice

### Colour

- Look at the design in greyscale. Where meaning vanishes, add text, an icon or a pattern. [learn/color-contrast]
- Offer a dark theme and a high-contrast one through the system preferences, and design the two in combination. [learn/color-contrast]

### Type

- Prefer familiar typefaces for reading text: practice makes them faster to read, not any special virtue. Neither serif nor sans has been shown to win. [learn/typography]
- Test a face with capital I, small l and 1, with b/d and p/q, and with "rn", which can close up into "m". [learn/typography]
- Keep ornate, handwritten and single-case faces away from reading text. Ration italics, capitals and bold. [learn/typography]
- Size text in relative units. Keep lines under 80 characters (40 for Chinese or Japanese), and don't justify them. [learn/typography; wcag 1.4.8 AAA]
- Pick heading levels for structure, without gaps, and style them separately. [learn/structure]

### Motion

- Honour the reduced-motion setting. Prefer to remove movement that explains nothing, or leave it off until people turn it on. [learn/motion]
- Treat 5 seconds as the standard's line, not a safe one: short or slight movement can also make people ill. [learn/motion]

### Focus

- Never remove the browser's outline without a better replacement. [learn/focus]
- Draw a focus style for each kind of background, change more than colour, and keep the number of styles low. [learn/focus]
- Focus is a state, so a custom mark must meet the 3:1 rule for controls. [wcag 1.4.11 AA]
- Draw default, hover, focus, active and disabled for every control, mark where focus starts and goes next, and note each colour pairing's ratio. [learn/design-ux]

### Forms

- Labels should stay visible while people type, and say what is required and in which format. [learn/forms]
- Prefer standard controls, group related fields such as an address, and confirm success as plainly as failure. [learn/forms]

### Pictures

- Describe what a picture says; for a picture that acts as a button, describe the action. Aim for 150 characters at most, and give charts a longer description that everyone can see. [learn/images]

## 3. How people perceive and decide

These are tendencies, not measurements of your users. Limits marked "ours" are our own judgement; the rest come from the sources.

### Seeing

- Group with space first, then a shared background or border, then a connecting line. *Limit (ours):* if everything is boxed, nothing is grouped. [law/law-of-proximity; law/law-of-common-region; law/law-of-uniform-connectedness]
- Things that look alike seem to work alike, so make links look different from plain text and give equal jobs equal looks. *Limit (ours):* likeness misleads when the jobs differ. [law/law-of-similarity]
- Make one thing per view stand out. *Limit:* rival accents cancel out, a loud one can pass for an advert, and colour or movement alone leaves people out. [law/von-restorff-effect]
- Keep real content away from advert-like shapes and places, and don't let two changes happen at once, or one goes unseen. *Limit:* what counts as noise depends on the person's goal. [law/selective-attention]

### Deciding

- Where speed matters, cut or stage the choices and recommend one. *Limit:* cut too far and the labels turn abstract. [law/hicks-law]
- When people need to compare, show options side by side and offer filters. *Limit (ours):* a long list people already know is not a hard choice. [law/choice-overload]
- Follow conventions, and spend novelty where it earns its keep. After a redesign, let people keep the old version for a while. *Limit:* a convention shouldn't block a better way once one is found. [law/jakobs-law; govuk]
- Take on the complexity yourself: some always remains, and it lands on either the system or the person. *Limit:* make a task easier and people may attempt harder ones. [law/teslers-law]
- Put help at the point of use, since people begin without reading. *Limit:* those who do learn the tool save time later, so keep the full guide. [law/paradox-of-the-active-user]

### Remembering

- Break content into labelled groups, and carry facts from screen to screen. *Limit:* seven is no quota for menu items. [law/millers-law; law/working-memory]
- In a row or list, put key items first and last. *Limit (ours):* this is about recall, not about finding things. [law/serial-position-effect]
- Design the hardest moment and the last one with most care. Bad moments stay longest. *Limit (ours):* a charming ending doesn't excuse a poor middle. [law/peak-end-rule]

### Acting and waiting

- Make frequent targets big, well spaced and near where the person is working. *Limit (ours):* if every button is big, none leads. [law/fittss-law]
- Answer within 400 ms; beyond that, show progress. *Limit:* the source also defends added delay and inaccurate bars. Use neither: honesty comes first. [law/doherty-threshold; rams]
- Show how far along people are. *Limit:* the source allows artificial progress; count only real steps. [law/goal-gradient-effect; rams]
- Accept messy input (spaces, dashes, odd formats), and tidy it. *Limit:* set bounds, and say clearly when they are crossed. [law/postels-law]
- Make it beautiful: that buys patience with small faults. *Limit:* it also hides them in tests, so watch what people do as well as what they say. [law/aesthetic-usability-effect]

## 4. Review checklist

Broad rules of thumb by Jakob Nielsen, for finding problems, not for proving there are none. [nng]

1. **Status:** after each action, is it clear at once what happened? [nng]
2. **Language:** are these the user's words and order, or ours? [nng]
3. **Way out:** are Cancel and Undo there, and easy to find? [nng]
4. **Consistency:** does it agree with itself, and with the platform? [nng]
5. **Prevention:** do defaults and limits stop slips? Are the costliest errors dealt with first? [nng]
6. **Recognition:** is anything needed here shown only on another screen? [nng]
7. **Efficiency:** do experts have shortcuts that beginners needn't notice? [nng]
8. **Focus:** does each element serve the main goal? Minimal doesn't have to mean flat. [nng]
9. **Recovery:** do errors say what went wrong and what to do, without codes? [nng]
10. **Help:** is it searchable, short, in steps, and near the task? [nng]

Then ask whether every input method works, whether work survives a timeout, and whether movement can be stopped. [learn/design-ux]

## 5. Needs and restraint

- Begin with evidence of what people need, which may differ from what they request. [govuk]
- Do less, reuse what works, and put the effort into making it simple to use, not only simple to look at. [govuk]
- If elegance and legibility collide, legibility should win. [govuk]
- Be consistent without being uniform: change a pattern when a better one turns up. [govuk]
- Start small, test with real users, and drop what fails. [govuk]
- Aim for an equal experience, not a bare substitute: adjustable captions, alerts that are announced as well as shown. [inclusive]
- Picture bright sun, a public place with the sound off, a first visit and a rushed one. [inclusive]
- Leave zoom, text size, orientation and contrast to the person. Prefer a "load more" button to endless scrolling. [inclusive]
- Offer a second route for complex tasks, such as a swipe plus an edit button. [inclusive]
- Put the main task first, on screen and in focus order, and reveal the rest when needed. [inclusive]
- Stay honest: never let a design promise more than the product does. [rams]
- Prefer what will last over what is in fashion, and leave no detail to chance. [rams]
- Take away until only the essential remains. Beauty is part of usefulness, not an extra. [rams]
- Count the energy and materials too; small savings add up. [govuk; rams]

## Gaps

- WCAG covers web content. For Mac and iPhone apps and for print, use the platform's or printer's own rules.
- Passing WCAG doesn't make a design usable by everyone, as the standard itself says. Test with disabled people.
- This is a designer's selection, not an audit list. Check the standard before claiming conformance.
- The web.dev pages date from 2022 and early 2023. Their focus page ties 3:1 to "Focus Appearance (Minimum)"; in the final standard that criterion is AAA. Their motion page words the flash threshold backwards. We follow WCAG on both.
- The laws are summaries. Two pages disagree on memory (7 plus or minus 2 items, or 4 to 7), and few say how strong an effect is.
- No source here gives a body text size, animation lengths or a spacing scale. Take those from the project.
