# Lesson section template

Copy this skeleton when building a new lesson section (listening, grammar, vocab, etc.).

## Required elements (in order)

1. **Breadcrumb** — `Unit N · Title › NLetter › Section name`
2. **Layout switcher** — Vertical / Horizontal toggle (top right)
3. **Lesson header** — yellow "1A" tag + section tag + title + "In this lesson, you:" outcomes card (active item bold)
4. **Photo band** — hero image with yellow-bordered caption
5. **Section header** — yellow label (LISTENING / GRAMMAR / etc.) + ink underline
6. **`.work-area`** wrapper containing:
   - **`.work-area-left`** (sticky in horizontal mode):
     - **Lead-in block** (coral, `--leadin-tint`) — speaking warm-up from the photo
     - **Warm-up block** (sage green, `--warmup-tint`) — "Before you listen/read/do X" with:
       - Structure explanation
       - Key phrases students will encounter
       - Verb/noun chips to tick off
       - 3-column strategy cards
     - **Audio player** (blue-tinted, if listening section) — custom player + Google Drive fallback iframe
   - **`.work-area-right`**:
     - **Exercise card(s)** — yellow left border, numbered inputs with hints
     - **Reveal answers** button → yellow-soft panel with possible answers
7. **Navigation footer** — progress dots (1/6, 2/6, …) + back + forward buttons

## CSS variables (must stay consistent)

```css
--yellow:#F2B900;
--yellow-dark:#D9A700;
--yellow-soft:#FFF4CC;
--ink:#1a1a1a;
--muted:#6b6b6b;
--line:#e8e8e8;
--card:#ffffff;
--bg:#faf9f6;
--focus:#FFE68C;
--success:#059669;
--accent-blue:#2b4a7a;    /* Listening */
--listen-tint:#f3f6fb;
--warmup-tint:#f0f7f4;    /* Pre-task preparation */
--warmup-accent:#5a8a71;
--leadin-tint:#fdf3ee;    /* Speaking warm-up */
--leadin-accent:#c9704b;
--leadin-border:#ead3c3;
```

## State persistence

Every section should use its own localStorage key:
```js
const KEY = 'outcomes-u{N}{letter}-{section}-v1';
// e.g. 'outcomes-u1a-listening-v3'
```

Autosave everything the student types, 400ms debounce.

## What NEVER goes into student view

- ❌ Audio transcripts
- ❌ Answer keys without a reveal button
- ❌ Teaching tips
- ❌ Timing markers
- ❌ Teacher's script
- ❌ "Common errors students make" notes

All of the above goes into the teacher mirror file only.

## Accessibility

- All interactive elements keyboard-accessible
- Focus states visible (yellow glow)
- Mobile falls back to vertical layout automatically
- No dark theme
