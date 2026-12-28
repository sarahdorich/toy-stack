# Toy Stack

3D-printable toys I design for our Toybox, with pictures, printing steps and the STL files for the ones I share. Parents come here to grab a toy, and engineers come to look around.

`docs/spec.md` says how the repo works and why. When a change makes it wrong, fix it in the same PR.

## Names

Stop and check the name before adding any toy. Full rules are in `docs/naming.md`.

- Subject first, then type: "Shark Treasure Box". About 6 words.
- As general as it can be without losing a search word. Words a kid or parent would type.
- No brands, characters, family names, inside jokes, dates, versions or "final".
- Part files say what the part is: `raptor-lid.stl`. Lowercase with dashes.
- The description uses the search words that didn't fit. 5 to 8 single-word tags, only true ones.

## Designing or changing a toy

Read `docs/designing.md` first, every time. It has the joint numbers that work, the ones that didn't, and the safety checks.

- For a boy or girl lifter in My Gym, read `docs/my-gym-lifters.md` too. It says what I want, what failed and every size.
- Start from its numbers. If a joint isn't in there, make a small test piece before the full part.
- Don't use one kind of joint's numbers for another. That's how the first shark got stuck shut.
- If a joint changes, check every other toy that uses it.
- Save parts as STL. `docs/file-formats.md` has the research and the two reasons to use a 3MF. Read it before adding one, because `.gitignore` and the scripts only know about STLs.
- When I tell you how a print went, good or bad, update the numbers and the lessons log in the same change. Say "likely" when we haven't proved the cause.
- If a part changes after I printed it, ask me if `printed: true` is still right.
- If a file that worked stops working, read `docs/printer-problems.md` before touching the design.

## Adding a toy

1. Settle the name. I share new toys by default, so it's `paid: false` unless I say to hold it.
2. If it's `paid: true`, add its line to `.gitignore` before copying anything in.
3. Put the STLs in `toys/<toy>/parts/` under their new names and write `toy.yml`, with every field in "Toybox listing" below.
4. Run `python scripts/render.py toys/<toy>` and open every picture. Redo any that are washed out, cut off or taken from a bad side.
5. Write the README, add the row to the main table, and add the toy to `GROUP` in `render.py` for the group picture.
6. Run `python scripts/check.py`.
7. If it's `paid: true`, run `backup.sh` in the private backup repo next to this one. Do the same after changing a held STL, or a design source or note in that repo.

`render.py` needs Python 3.13.

## Where the designs live

This repo is the source of truth. I upload to Toybox from `toys/`, so new designs and new versions go straight in here. When a part changes, replace the file, render it again and update the README. Don't keep old versions next to it.

Nothing is held right now. If I hold a toy, git ignores its STLs. They're on my computer and in the private backup repo, nowhere else. Never delete, move or replace one without asking me, and never run `git clean` with `-x` or `-X`.

## Toybox listing

Toybox won't take a toy without these, so every `toy.yml` has all of them, even for a toy I'm holding. If you change a toy's parts or how it goes together, update them. I upload by hand with `docs/toybox-upload.md`.

- **Title** is `name` and **models** are `parts`.
- **`description`** sells the toy: what it is, what's fun about it, and the search words. Printing steps don't go here.
- **`special_instructions`** is how to print it and put it together, in short sentences that match the README. Always say "100% size", "Support set to None", what to print first, how it fits together, and "Not for children under 3".
- **`original_source`** is `My own design, https://www.shredstack.net`. If any of it started from someone else's design, stop and ask me.
- **`license`** is `CC BY-NC 4.0` when `paid: false` and `All Rights Reserved` when `paid: true`.

## Never

- Never commit an STL for a `paid: true` toy. Git history is permanent.
- Never set `printed: true` or call something tested unless I said it printed well.
- Never let a render pass for a photo.

## Privacy

This repo is meant to be public. No kids' names, ages, faces or school. "My kids" is fine. Nothing about neighbors, gifts or who a box was made for. No paths from my computer or private links. Strip location data from photos.

## Voice

First person, warm and direct. Plain words, short sentences, an exclamation mark now and then. No sales talk, emoji headings, em dashes or closing summaries. Don't make up stories, print times or facts about my family. Leave `[SARAH: what's needed]` instead and tell me about it.

## Keep it simple

Plain functions, one docstring per script, no classes or frameworks. A script over about 150 lines is doing too much. Work on my current branch. Don't create a new one unless I say so. When I do, name it `sd-short-topic-YYYYMMDD`. Commits are small and plain, like "add shark treasure box".
