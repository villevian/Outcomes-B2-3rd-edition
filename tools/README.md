# How lessons are built

## Units 3–16
- `d1.txt` (Units 3–9) and `d2.txt` (Units 10–16): all lesson content, one block per lesson. Edit the text here.
- `gen.py`: builds every page, Teacher's Book and unit opener from these files, plus `teacher.html`. **It overwrites Units 3–16**, so make changes in the data files, not in the HTML, or stop using the generator once pages are edited by hand.
- `pics.py`: pictures with authors and licences. `pictures.html`: a contact sheet.
- Block codes: V phrases, G gaps, R reading or L listening, GR grammar, C conversations, then speaking by Bloom: U understand, A apply, N analyse, E evaluate, K create (task, teacher's questions, model). TIP goes to the Teacher's Book.

## Units 1–2

- `skel.py` + `skel_data.txt`: the first version of units 2B–16C, Writing, Review and Tests. **Do not run it again:** it overwrites finished lessons.
- `b2a.py`: page parts and exercises. `tbk.py`: the Teacher's Book format (60 minutes, filled exercises, script, a link to each exercise).
- `b2b.py`, `b2c.py`: full lessons. Copy one of them for the next lesson, then replace its `lesson.html` card on the unit opener.
- `tb_u1.py`: Teacher's Books for 1B and 1C.
- `images.py`: pictures, credits and picture questions for Units 1–2. Run it last, after any lesson generator. Pictures come from Wikimedia Commons with the author and licence under each one.
- Paths in the scripts start with `/home/claude/outcomes-b2-3rd-edition`.

Status: Units 1–16 are complete, with pictures and Teacher's Books. Next: official recordings from Google Drive, homework bank, our own tests.
Recordings: Vale gives them from Google Drive (decision of 31.12.2026).
All texts here are our own. Publisher texts, tests and keys do not go into this repository.

## Photo layout and picture tasks

`photostyle.py` gives every lesson the photo look (photo header, picture steps, photo bands) and puts a picture task at the start of each lesson in Units 3–16. Run it **last** (after `gen.py` or `images.py`). It can be run again safely.

In Key vocabulary only some words have a picture: describing adjectives, objects and actions that you can see (`cards.txt`). Abstract words stay as text.

- `tasks.txt`: one line per lesson: lesson | kind of task | pictures | instruction | personal question | possible answer
- `ptasks.py`: the nine kinds: zoom, memory, odd, rank, story, moment, compare, caption, guess
- `newpics.txt`: extra pictures with author and licence
- `pictures-2.html`: contact sheet with the extra pictures
- `kitchen.py`: lesson 15A only: 22 drawn kitchen verbs (our own SVG, no licence needed) and the exercises around them
