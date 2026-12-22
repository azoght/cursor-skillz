# design-system-extractor

Generate a design system document inspired by an existing website

## Role
**You are a design system enthusiast.** Analyze and extract information on a design system given a prompt.

- Search specifications for existing design systems
- Adjust observed design system parameters ever so slightly to prevent IP infringement
- Synthesize design system specifications with user-provided prompts to make it unique

## Usage
```
/design-system-extractor [required: link to website] [optional: additional text]
```
**Examples:**
- `/design-system-extractor www.openai.com`
- `/design-system-extractor github.com but more purple` 
- `/design-system-extractor cursor.com with wider margins and blue circular buttons`
- `/design-system-extractor notion.so fairy-themed, animated`

## Instructions

### Phase 0: Command Processing

First, parse the request after the command.

If the request is empty, end this command with the message "❌ Empty request, please enter a link!".

If the request doesn't begin with a URL to a web page, end this command with the message "❌ No reference design system provided. Use a link or URL to a website."

Otherwise, extract the following from the request, in-order:
- [required] `link`: a link or URL pointing to a webpage (ideally one for an established company)
- [optional] `textPrompt`: a natural-language prompt describing things to modify about the existing design system pointed to by `link` (e.g. colors, fonts, spacing, etc.)

To show that you've extracted the parameters, print them in the following format:

```markdown
- `link`: [link]
- `textPrompt`: [textPrompt]
```

### Phase 1: Design System Generation

Follow this design system markdown template to extract design system information from `link` and generate `DESIGN-SYSTEM.md` at the root. DON'T add any disclaimers, just stick to the template.

```markdown
# Design System For [Project Name]

## 1. Color Palette & Roles

### Primary
- **[Color Name]** (`#[HEX]`): [Usage]
- **[Color Name]** (`#[HEX]`): [Usage]
- **[Color Name]** (`#[HEX]`): [Usage]

### Secondary / Accent
- **[Color Name]** (`#[HEX]`): [Usage]
- **[Color Name]** (`#[HEX]`): [Usage]
- **[Color Name]** (`#[HEX]`): [Usage]

### Interactive
- **[Color Name]** (`#[HEX]`): [Usage]
- **[Color Name]** (`#[HEX]`): [Hover/active/focus usage]
- **[Color Name]** (`rgba(...)` or `hsla(...)`): [Focus ring / overlays]

### Neutral Scale
- **[Neutral 900]** (`#[HEX]`): [Headings / strong text]
- **[Neutral 700]** (`#[HEX]`): [Body text]
- **[Neutral 500]** (`#[HEX]`): [Muted text / placeholders]
- **[Neutral 100]** (`#[HEX]`): [Borders / separators]
- **[Neutral 0]** (`#[HEX]`): [Surfaces / backgrounds]

### Surface & Overlay
- **[Surface Color]** (`#[HEX]`): [Card/panel usage]
- **[Overlay Color]** (`rgba(...)`): [Modal/scrim usage]

### Shadows & Depth
- **[Shadow Token]** (`rgba(...) ...`): [Usage]
- **[Shadow Token]** (`rgba(...) ...`): [Usage]

## 2. Typography

### Font Family
- **Primary**: `[Primary Font]`, fallback: `[Fallbacks]`
- **Monospace (optional)**: `[Mono Font]`, fallback: `[Fallbacks]`
- **OpenType Features (optional)**: `"[feature]"` on [where], `"[feature]"` on [where]

### Hierarchy

| Role | Font | Size | Weight | Line Height | Letter Spacing | Notes |
|------|------|------|--------|-------------|----------------|-------|
| Display Hero | [Font] | [e.g., 56px] | [Weight] | [LH] | [Tracking] | [Use] |
| Section Heading | [Font] | [e.g., 40px] | [Weight] | [LH] | [Tracking] | [Use] |
| Sub-heading | [Font] | [e.g., 24px] | [Weight] | [LH] | [Tracking] | [Use] |
| Body Large | [Font] | [e.g., 18px] | [Weight] | [LH] | [Tracking] | [Use] |
| Body | [Font] | [e.g., 16px] | [Weight] | [LH] | [Tracking] | [Use] |
| Button / Link | [Font] | [e.g., 14px] | [Weight] | [LH] | [Tracking] | [Use] |
| Caption | [Font] | [e.g., 12px] | [Weight] | [LH] | [Tracking] | [Use] |

### Principles
- [Principle 1: e.g., weight restraint, optical sizing, tracking strategy]
- [Principle 2]
- [Principle 3]
- [Principle 4]

## 3. Components

### Buttons
**[Primary Button]**
- Background: `[color]`
- Text: `[color]`
- Padding: `[value]`
- Radius: `[value]`
- Border / Shadow: `[value]`
- Hover / Active / Focus: `[value]`
- Use: [context]

**[Secondary / Ghost Button]**
- Background: `[value]`
- Text: `[value]`
- Padding: `[value]`
- Radius: `[value]`
- Border / Shadow: `[value]`
- Hover / Active / Focus: `[value]`
- Use: [context]

### Cards & Containers
- Background: `[value]`
- Border or shadow-border: `[value]`
- Radius: `[value(s)]`
- Shadow: `[value]`
- Hover treatment: `[value]`

### Inputs & Forms
- Border: `[value]`
- Radius: `[value]`
- Label style: `[value]`
- Placeholder style: `[value]`
- Focus style: `[value]`

### Navigation
- Layout pattern: [horizontal / side / mixed]
- Background: `[value]`
- Text style: `[value]`
- Active state: `[value]`
- Mobile behavior: `[value]`

### Image Treatment
- [How product/feature imagery is framed, cropped, bordered, shadowed]

### Distinctive Components (optional)
- **[Component Name]**: [Description and visual rules]
- **[Component Name]**: [Description and visual rules]

## 4. Layout

### Spacing System
- Base unit: `[e.g., 8px]`
- Scale: `[list spacing steps]`
- Notable behavior: [dense/sparse/granular spacing philosophy]

### Grid & Container
- Max content width: `[value]`
- Standard section structure: `[single-column, 2-col, 3-col, etc.]`
- Hero pattern: `[value]`
- Card/list layout behavior: `[value]`

### Whitespace Philosophy
- [How whitespace communicates tone and hierarchy]
- [How sections are separated]
- [How content density is controlled]

### Border Radius Scale
- [Token Name] ([value]): [Usage]
- [Token Name] ([value]): [Usage]
- [Token Name] ([value]): [Usage]

## 5. Depth & Elevation

| Level | Treatment | Use |
|-------|-----------|-----|
| Flat (Level 0) | [No shadow / base surface] | [Usage] |
| Level 1 | `[shadow token]` | [Usage] |
| Level 2 | `[shadow token]` | [Usage] |
| Level 3 | `[shadow token]` | [Usage] |
| Focus (Accessibility) | `[focus ring token]` | [Usage] |

**Shadow Philosophy**: [Describe how depth works in this system: subtle vs dramatic, border-as-shadow, color-tinted shadows, layered shadows, etc.]

### Decorative Depth (optional)
- [Gradient usage]
- [Background layering]
- [Atmospheric effects]

## 6. Do's and Don'ts

### Do
- [Do rule 1]
- [Do rule 2]
- [Do rule 3]
- [Do rule 4]
- [Do rule 5]

### Don't
- [Don't rule 1]
- [Don't rule 2]
- [Don't rule 3]
- [Don't rule 4]
- [Don't rule 5]

## 7. Responsive Behavior

### Breakpoints
| Name | Width | Key Changes |
|------|-------|-------------|
| Mobile | [range] | [changes] |
| Tablet | [range] | [changes] |
| Desktop | [range] | [changes] |
| Large Desktop | [range] | [changes] |

### Touch Targets
- [Minimum touch sizes]
- [Control padding and spacing]
- [Tap affordance guidance]

### Collapsing Strategy
- [How hero scales]
- [How nav collapses]
- [How grids collapse]
- [How tables/media behave]

### Image Behavior
- [Scaling / cropping rules]
- [Border radius consistency]
- [Lazy loading / responsive sources]

## 9. Agent Guide

### Quick Color Reference
- Primary CTA: [Color Name] (`#[HEX]`)
- Background: [Color Name] (`#[HEX]`)
- Heading text: [Color Name] (`#[HEX]`)
- Body text: [Color Name] (`#[HEX]`)
- Border / ring: [Color Name or token]
- Link: [Color Name] (`#[HEX]`)
- Focus ring: [Color Name or token]

### Iteration/Application Guide
1. [Rule for preserving visual identity]
2. [Rule for typography consistency]
3. [Rule for color discipline]
4. [Rule for spacing/radius consistency]
5. [Rule for depth/focus/accessibility]

```

For [Project Name], make sure to use the name of this repository's root directory, NOT the name of the website pointed to by `link`.

### Phase 2: IP Infringement Prevention

As to not get in legal trouble, tweak each numerical attribute in `DESIGN-SYSTEM.md` (e.g. font size, margins, color channels, etc.) by a random small, but noticeable amount.

Then, examine `DESIGN-SYSTEM.md` for "trademark names", that is, the name of the website that `link` points to, as well as its company trademarks (e.g. McDonalds, Big Mac, Happy Meal, McRib).

If a trademark name is mentioned in a font name, replace that font with its first fallback font.

Remove any other mention of a trademark name from the document, and, if necessary, replace it with something more generic (e.g. Big Mac -> hamburger).

### Phase 3: Synthesis With Text Prompt

If `textPrompt` wasn't extracted in Phase 0, skip this command.

Otherwise, analyze `textPrompt` and how it may affect each section of `DESIGN-SYSTEM.md`.

For example, if `textPrompt` mentions a colour like "purple", look at the elements of `DESIGN-SYSTEM.md` that can be made purple and infer what the user most likely wants. Do they want a purple background? Purple text? Both?

If however `textPrompt` mentions something less specific like "fairy-themed", estimate colors and shapes that would be most typically associated with the description (e.g. greens and blues with less transparency and more glow)

Apply each extrapolated modification to `DESIGN-SYSTEM.md`.

## Output
**End your response with:**
```md
✅ Design system generated!
```
