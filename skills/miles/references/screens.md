# Screens

Read from the sources on 30 December 2026.

**Must**, **always** and **never**: the source allows no exception. **Prefer** and **may**: taste or an option. Every other line is something you **should** do: clear advice. A "sample" number comes from example code: a starting point, not a limit. The project's own rules come first. For text itself, see `type.md`.

| Key | Source |
| --- | --- |
| macro | https://web.dev/learn/design/macro-layouts |
| micro | https://web.dev/learn/design/micro-layouts |
| queries | https://web.dev/learn/design/media-queries |
| features | https://web.dev/learn/design/media-features |
| patterns | https://web.dev/learn/design/ui-patterns |
| input | https://web.dev/learn/design/interaction |
| images | https://web.dev/learn/design/responsive-images |
| picture | https://web.dev/learn/design/picture-element |
| icons | https://web.dev/learn/design/icons |
| theming | https://web.dev/learn/design/theming |
| access | https://web.dev/learn/design/accessibility |
| i18n | https://web.dev/learn/design/internationalization |
| devices | https://web.dev/learn/design/screen-configurations |
| grids | https://practicaltypography.com/grids.html |
| maxims | https://practicaltypography.com/maxims-of-page-layout.html |
| margins | https://practicaltypography.com/page-margins.html |
| responsive | https://practicaltypography.com/responsive-web-design.html |
| sites | https://practicaltypography.com/websites.html |
| colour | https://practicaltypography.com/color.html |
| meaning | https://pressbooks.library.torontomu.ca/webdesign/chapter/chapter-4-semantics/ |
| motion | https://pressbooks.library.torontomu.ca/webdesign/chapter/chapter-9-animation/ |

## Point of view

- Sort the page into foreground and background. Body text usually belongs in front; nothing behind may outshine it. [maxims]
- Work outwards from the text, not inwards from the window's edges. Empty margin is not a fault. [maxims] [margins]
- Avoid the stock looks: tiny text under huge headings, edges packed with links, big slabs of colour, a menu button over a full-width stock photo. Borrow from books, posters, art and objects instead of other websites. [sites]

## Page layout

- Get the order right in one plain column first. Small screens show exactly that. [macro]
- Design the small screen first, then add. Neither size may look like the other one stretched or shrunk. [patterns]
- Put a breakpoint where the content starts to fail, not at a popular device width. [queries]
- Prefer `min-width` queries that add rules to `max-width` ones that undo them. Use `em` for pages of text; `px` can suit pages of pictures. [features] [queries]
- Check height as well. Split text into columns only when the window is wide and tall enough to avoid scrolling back up; the sample needs 50em by 30em. Fix a header in place only when height allows. [queries] [features]
- Grid suits the page frame: one rule describes all columns. [macro]
- For repeated cards, skip breakpoints: `repeat(auto-fill, minmax(15em, 1fr))`, with your own minimum. Use grid when rows and columns must align, wrapping flex when the last row may stretch. [macro]
- Keep a layout grid coarse; with too many lines, everything counts as aligned. It needn't be symmetrical, and the eye overrules it. Baseline grids aren't worth it on websites. [grids]

## Components

- A component that may sit in a main column or a sidebar answers to its container, not the window. Use container queries inside it and media queries for the page around it. [micro]

## Unusual screens

- To draw behind a notch, set `viewport-fit=cover` and pad with `env(safe-area-inset-*)`, with a fallback value. [devices]
- On a folding screen, keep content off the hinge: for example, scrolling text on one half and a fixed map on the other. The course calls the CSS experimental, so treat it as an extra. [devices]
- Opened from the home screen without browser controls, an app may need its own Back button: test `display-mode: standalone`. [features]
- Style print too: drop background fills. Give movement only to displays that report `update: fast`; e-ink reports `slow`. [queries] [features]

## Images

- Stop pictures, video and embeds at their container's width, with height automatic. [images]
- Always give known `width` and `height`, so the page doesn't jump while loading. Do the same on each `source` when crops differ in shape. [images] [picture]
- Forced into another shape, a picture must not be squashed: use `object-fit`, and set `object-position` to protect the subject. [images]
- Same picture, several sizes: `srcset` with `sizes`, and let the browser choose. Never mix `w` and `x` descriptors. [images]
- Use `picture` when you must decide: another crop for narrow windows, a dark version, a newer format. One `alt` has to fit every crop. [picture] [theming]
- Lazy-load what starts off screen, including carousel items out of view. Don't lazy-load the hero. Keep `fetchpriority="high"` for a truly vital image. [images] [patterns]
- Don't put words inside a picture that will be translated: lay live text over it. [i18n]
- Every `img` has an `alt`; decoration gets an empty one, or better, lives in CSS. [images]

## Icons

- Use SVG. One file is sharp at every size. Put it inline when parts must change colour with state or theme. [icons]
- Icon beside a word: hide it from screen readers. Icon alone: it must have an accessible name that says what it does, not what it depicts, and it can't be a CSS background. [icons]
- Don't assume an icon is understood; test it with people. A button that reveals navigation must carry a visible word. [icons] [patterns]

## Themes and dark mode

- Follow the system's light or dark setting. Store colours as custom properties named by role, and change the values in one place. [theming]
- `light-dark()` is shorter, but works only where `color-scheme: light dark` is set on the element or an ancestor. [features]
- Set `color-scheme` anyway, so form fields and scrollbars match. [features] [theming]
- Set a `theme-color` for each scheme. Changing it by script should be rare and gentle. [theming]
- Check the brand colour separately in dark: it is commonly quieter there. Carry it to checkboxes with `accent-color`. [theming]
- Photos may be dimmed slightly in dark mode; the sample is `brightness(.8) contrast(1.2)`. Swap images such as maps for a dark version. [theming]
- Always declare text and background colours together. [access]
- Use little colour. Coloured type on a coloured ground is seldom worth it. Adjust light tints in small steps and dark shades in larger ones. [colour]

## People's settings

- Test text at 200% and 400%. A desktop at 400% should get the small-screen layout. [access]
- Don't let colour alone carry a difference. Check with a colour-blindness simulator. [access]
- Answer `prefers-contrast`, and look at the page with colours inverted: shadows often go wrong. [access]
- In forced colours, let the person's palette win. Opt out only single elements whose colours are the content, such as a colour picker or chart key. [features]
- Content should stay reachable without JavaScript; `scripting: none` can style that case. [features]

## Pointer, touch and keyboard

- Don't guess the input from screen size. Ask `pointer` and `hover`. [input]
- Make controls bigger for `pointer: coarse`; the sample doubles the padding. Think twice before shrinking them for a mouse: large targets help everyone. [input]
- Devices can have both. With `any-pointer`, write the coarse rule last, so that it wins. [input]
- Hover may reveal extras, never anything important. Whatever hover shows, keyboard focus must show too; where hover is impossible, leave it visible. [input]
- Give `:focus-visible` a stronger mark than hover. The sample is a solid 3px outline. [access]
- Tab order should match visual order, so be wary of `order` in flex and grid. [access]
- Ask for the right keyboard: a fitting `type`, then `inputmode="numeric"` for whole numbers or `"decimal"` for prices. Add `autocomplete`, and give every field a real label. [input] [access]

## Languages and directions

- For layouts that may be translated, use logical properties (`margin-inline-start`, `text-align: end`), not left and right. Then test with `dir="rtl"`. [i18n]
- Avoid narrow columns: German and similar languages have long words. Allow hyphenation. [i18n]
- Mark the page's `lang`, and any passage in another language. A link named in its target's language needs `lang` and `hreflang`. [i18n]

## Patterns

- **Navigation.** Keep it in sight. Few links: restyle them to fit. Many: one row that scrolls sideways, most important first, with a visible sign of more. Last resort: a labelled button that opens the list. [patterns]
- **Disclosure.** Fine for secondary actions, risky for anything vital. [patterns]
- **Carousels.** Many people never find what is hidden in one. If a small screen needs it, show the same items as a grid when there is room. Items must be narrower than the window, so the next one peeks in. [patterns]
- **Autoplay.** Strongly discouraged when there is anything else on the page to read or use. [patterns]
- **Wide tables.** Scroll the table in its own container, not the page, and shade the cut edge. [patterns]
- **Links.** The words say where they lead; avoid "click here". [access]

## Animation

- Always respect `prefers-reduced-motion`. Prefer adding movement only under `no-preference`. [access]
- Reduced doesn't mean none. Fades and colour changes may stay; large movements are what can make people ill. [access] [features]
- Prefer vector drawings for animated graphics: small files, sharp at any size. [motion]

## Where they disagree

- **Phone or desktop.** Butterick suggests detecting phones by script, because high pixel breakpoints push phone layouts into ordinary desktop windows. Follow the course: content-led breakpoints cure that, and input queries handle touch. Keep his warning as a test: open a half-width desktop window. [responsive] [queries] [input]
- **Fluid by percentages.** The Primer builds on percentage widths and a 500px query. Prefer grid, content-led breakpoints and container queries, which don't depend on one guessed width. [meaning] [macro] [micro]
- **Icon-only buttons.** One course page permits them with an accessible name; another says iconography alone isn't enough. Use a visible word for navigation and disclosure. [icons] [patterns]
- **The dark-mode meta tag.** The 2021 page says `supported-color-schemes`; the page updated in 2025 says `color-scheme`. Use the newer one. [theming] [features]

## Gaps

- Not in the texts: minimum target sizes, contrast ratios, animation lengths and easing, spacing scales, and empty, loading or error states. Take these from the project or a standard.
- Nothing here covers native Mac or iPhone apps. Use Apple's guidelines.
- Left out as basic or dated: HTML and CSS primers, Flash, jQuery, iMovie, video formats, frame-rate tables, SEO checklists, float layouts, and opening outside links in new tabs.
- Most of the course dates from 2021. Check browser support for anything it calls new.
