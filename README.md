# Outcomes B2 — 3rd Edition (Upper-Intermediate)

Interactive LMS materials for the **Outcomes 3rd Edition Upper-Intermediate** English course, built for Softr-based delivery with student/teacher split views.

Author: **Vale (Valentyna Hordiienko)** · Middle Learning Architect · [villevian](https://github.com/villevian)

> 📌 **Working rule for this project:** every file we build goes into this repo. No file lives only in a chat message or a local-only download. Course Book, unit openers, lesson sections, assets, CSVs — all pushed to `main` as they're produced.

## 🌐 Live site (once GitHub Pages is enabled)

To view the HTMLs as an actual website (not source code):

1. Go to Settings → Pages
2. Source: **Deploy from a branch** → Branch: **main** / **/ (root)** → Save
3. Wait 1–2 minutes

Then every file is reachable as:

```
https://villevian.github.io/Outcomes-B2-3rd-edition/<path>
```

**Starter pages:**

- Course Book: `/course-book.html`
- Unit 1 opener: `/units/unit-01-entertainment/opener.html`
- 1A Listening: `/units/unit-01-entertainment/1a-what-kind-of-things/student/listening.html`
- 1A Grammar: `/units/unit-01-entertainment/1a-what-kind-of-things/student/grammar.html`

> ⚠ Private repos need GitHub Pro/Team to publish Pages. If on free plan, switch repo visibility to public — URLs are long and not indexed, so safe for class use.

---

## 📁 Repo structure

```
outcomes-b2-3rd-edition/
├── README.md              ← this file
├── docs/                  ← project documentation, methodology notes
├── templates/             ← reusable HTML skeletons for new lessons
├── vocabulary/            ← Vocabulary Builder CSVs for Softr import
│   ├── units-index.csv    ← 16 units: number, title, pages
│   ├── unit-01.csv        ← Unit 1 words with UA translations
│   ├── unit-02.csv
│   └── …
└── units/
    ├── unit-01-entertainment/
    │   ├── opener.html                    ← Unit cover page
    │   ├── assets/                        ← unit-wide images
    │   └── 1a-what-kind-of-things/
    │       ├── assets/                    ← lesson-wide images
    │       ├── student/                   ← student-facing pages
    │       │   └── listening.html         ← Section 1 of 6 in lesson 1A
    │       └── teacher/                   ← teacher's book pages
    │           └── listening.html         ← same content + script + tips
    ├── unit-02-sightseeing/
    └── …
```

---

## 🎯 Lesson 1A architecture (template for all other lessons)

Each lesson is split into **6 sections**, each a standalone HTML page:

| # | Section | Content type | File |
|---|---|---|---|
| 1 | **Listening 1** | audio + reconstructive task | `student/listening.html` |
| 2 | **Grammar** | grammar box + gap-fill + reflection | `student/grammar.html` |
| 3 | **Vocabulary** | word matching + collocations | `student/vocabulary.html` |
| 4 | **Listening 2** | fast speech chunks | `student/listening-2.html` |
| 5 | **Developing Conversations** | functional language + rewrites | `student/conversations.html` |
| 6 | **Conversation Practice** | partner guide + speaking timer | `student/practice.html` |

Each **student/** page has a mirror in **teacher/** with:

- 📝 Teacher's script (what to say, how to introduce)
- ✅ Answer keys always visible
- ⏱ Timing within the 60-min lesson
- 💡 Additional questions / stretchers
- 🎙 Full audio transcript with speaker labels
- 🎯 Teaching tips and common error notes

---

## 🎨 Design system

Textbook-inspired, light theme only:

- **Primary accent**: `#F2B900` (Outcomes yellow)
- **Lead-in color**: `#c9704b` (coral)
- **Warm-up color**: `#5a8a71` (sage green)
- **Listening tint**: `#2b4a7a` (navy blue)
- **Typography**: Inter (400–800)
- **Max width**: 1100px (vertical) · 1400px (horizontal)
- **Layout**: student can toggle Vertical / Horizontal view (desktop only)

Design principles:
- Yellow signature "1A" tag (mimics printed textbook)
- Big photo bands between sections
- Autosave for all student input (localStorage per lesson)
- Reveal buttons for self-check; never show answers automatically
- No dark theme

---

## 🎧 Audio workflow

Audio files live in Vale's private Google Drive folder (shared with students via class account).

**Two audio delivery options** per lesson:
1. **Google Drive iframe** — zero-config, works immediately (current default)
2. **Direct MP3** — set `DIRECT_MP3_URL` in the page's `<script>` to activate custom player with Speed / Back 5s / Forward 5s

To migrate to direct URLs: upload mp3 to Softr File Storage or GitHub Pages, paste the URL into the script variable.

---

## 📚 Vocabulary builder

Each unit's vocabulary is a CSV with columns:

`Word, Unit, Lesson, IPA, Part of Speech, Definition, Example, Collocates, Derivatives, Ukrainian`

- Parsed from official Outcomes Vocabulary Builder PDFs
- `Lesson` field splits each unit into A/B/C/D sub-lessons (via "Pages X–Y" markers)
- `Ukrainian` column has 2–3 living variants per word, grounded in the Definition + Example
- Import directly into Softr Data as a single table

Units done: **1, 2** (158 words total with UA translations)

---

## 🚀 How to deploy to Softr

1. Create a page in Softr for each lesson section
2. Add **Embed Custom Code** block
3. Paste the full HTML from the corresponding `student/*.html` file
4. Upload images from `assets/` to Softr File Storage, update `src=""` paths
5. For teacher pages: create separate Softr pages restricted to teacher user role

---

## 📝 Working principles

- **Legal audio only**: official National Geographic Learning files, never scraped copies
- **Student view first, teacher view second**: build the clean student experience, then layer teacher scaffolding
- **Pre-listening scaffolding**: every listening starts with lead-in + warm-up (don't just press play)
- **Textbook authenticity**: use real Outcomes photos, captions, and page references
- **Ukrainian context**: translations are living, not dictionary-rigid

---

## ✅ Progress tracker

| Unit | Opener | 1A | 1B | 1C | 1D | Vocab | Teacher book |
|---|---|---|---|---|---|---|---|
| 1 Entertainment | ✅ | ✅ (all 6) | Vocabulary, Speaking | ✅ (audio pending) | — | ✅ | — |
| 2 Sightseeing | — | — | — | — | — | ✅ | — |
| 3 Things you need | — | — | — | — | — | — | — |
| … | | | | | | | |

**1A complete** — all 6 sections live:
1. Listening · Do you … much? (with Google Drive audio)
2. Grammar · Habits (tend to / used to / would)
3. Vocabulary · 10 adjectives for films, music, books (drag-and-drop)
4. Listening 2 · Two people talk about films (fast speech chunks)
5. Developing Conversations · Disagreeing politely (softener bank, rewrites)
6. Conversation Practice · Student A/B guide + speaking timer + wrap-up

**1B in progress** — Vocabulary (Plots) and Speaking are live; Reading and Teacher's Book are not in the repo yet. 

**1C** — all 4 sections live: Vocabulary, Listening, Grammar (adjectives and adverbs), Speaking Task. The recording is pending: save it as `1c-in-the-picture/audio/1c_museum_guide.mp3` and the player appears by itself. Script: `1c-in-the-picture/teacher/listening-script.html`.

**Next**: finish 1B, then build Teacher view mirror pages for all of 1A.
