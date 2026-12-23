# STL or 3MF?

Toybox takes both. I looked into switching to 3MF on Dec 23, 2026, and decided to stay with STL. This is what I found, so nobody has to look it up again.

## The rule

**Every part is an STL, unless it needs something an STL can't hold.** There are two reasons to use a 3MF:

1. **One piece has more than one color,** like a shark with white teeth that prints in one go.
2. **Several parts have to stay in an exact position together** in one file.

A complicated shape isn't a reason. Both formats store a shape as triangles, and turning an STL into a 3MF doesn't add any detail.

## What I checked

All 60 STLs in `toys/`, each one turned into a 3MF and compared. The converted files weren't kept.

| | STL | 3MF | For these toys |
|---|---|---|---|
| Shape | Triangles | Triangles | Same triangle count, size and volume in all 60 |
| Holes in the shape | Can happen | Less likely | All 60 STLs are already watertight |
| Units | Not saved | Saved | Mine are all in mm, and `check.py` catches a part that's too big for the printer |
| Size of all 60 | 58 MB | 18 MB | The biggest STL is only 6.4 MB |
| Color | None | Can be saved | [My printer](my-printer.md) prints one color at a time |

## What Toybox says

- [Its home page](https://www.toybox.com) says: "The platform currently supports STL, OBJ, 3MF and gCode."
- It also sells the Luna, a printer that holds four colors and switches by itself. That's when 3MF could start to matter.

I couldn't find out whether Toybox:

- keeps the colors in a 3MF
- keeps parts where I put them
- uses print settings saved in a 3MF

Its [help page on file formats](https://maketoys.zendesk.com/hc/en-us/articles/360035016312-What-file-formats-can-I-import-in-the-Creator-Space) may say. It blocks automated tools, so open it in a browser.

## Before adding the first 3MF

1. Import a small two-color 3MF into Toybox and see what it keeps. Write the answer here.
2. Update the places that only know about STLs:

| Where | What happens to a 3MF now |
|---|---|
| `.gitignore` | A held toy's 3MF isn't ignored, so it could be committed by accident |
| `scripts/check.py` | It doesn't notice a held toy's 3MF in git, or one that's missing from `toy.yml`. Reading one also needs `lxml` in `requirements.txt` |
| `scripts/render.py` | It can't open one, so there's no picture |
| `.github/workflows/release.yml` | It's left out of the zip |
| `.gitattributes` | It isn't marked as binary |
| `backup.sh` in the private backup repo | It isn't backed up |

I left these alone on purpose, because there are no 3MFs here yet. **If the toy is `paid: true`, fix `.gitignore` before the file goes in its folder.** Git history is permanent.

## More to read

- [Onshape on STL and 3MF](https://www.onshape.com/en/resource-center/tech-tips/stl-vs-3mf-files-additive-manufacturing)
- [Prusa on why it likes 3MF](https://blog.prusaprinters.org/3mf-file-format-and-why-its-great)
