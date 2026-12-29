# How this repo works

This is a living document. It says what `toy-stack` is, the decisions behind it and what's left to do. If a change makes something here wrong, fix it in the same PR.

Last checked against the repo: Dec 23, 2026.

## What it's for

A home for the toys I design and print on our Toybox. It has two readers:

1. **A parent or a Toybox reviewer.** They want to see the toy, know if it prints well and grab the files.
2. **Another engineer.** They should find it tidy and easy to follow.

It should look like one person's well-kept project. Small, clear, no ceremony.

## Decisions

| Decision | Why |
|---|---|
| The repo lives at `sarahdorich/toy-stack`, my personal account | It's a personal project, and a personal GitHub plan costs less than an org one |
| It stays private until I say it's ready, then goes public | Git history is permanent, so I want to look it over first |
| Every toy is shared, STLs and all, even the ones I'm still testing. New toys are too, unless I say to hold one | I decided to open source all my designs for now. A README says so when a toy isn't fully printed yet |
| I can still hold a new toy with `paid: true` | A shared file can't be taken back. A held one can be shared any time |
| Designs I share are CC BY-NC 4.0 and scripts are MIT | Print, share and remix with credit, but don't sell |
| A toy I'm holding is All Rights Reserved | I can open it up later, but I can't take a Creative Commons license back |
| This repo is the source of truth for the designs. I upload to Toybox from `toys/` | One place to look, so I never print an old version |
| `toy.yml` and the pictures here are the only copy | shredstack.net reads them from this repo, so nothing has to be kept in sync |
| The two dinosaur volcanoes are one toy with two lids | The volcano file was the same in both |
| The house kit's wall packs all have thin bars between the walls | They worked way better than the thicker ones, so I took those out |
| In the house kit, tiles that print flat are 2.8 mm and the packs that print standing up are 2.5 mm | The flat ones came out thinner. The printed plain walls are the guide, and the 2.8 mm tiles aren't printed yet |
| `floor-tile.stl` and `plain-wall.stl` are the same tile | A parent looking for the floor should find it in `floor/` |
| All the gym equipment is in `toys/my-gym/` | One place to look when you're printing a gym. Gym-themed toys that aren't equipment, like the kettlebell box and the workout dice, stay in `toys/` |
| What I learn goes in `docs/designing.md`, with one row in its log for each surprise | A toy's README is for the person printing it. The numbers and mistakes need one home, so the next design starts from them |
| Every part is an STL, not a 3MF, unless it needs several colors in one piece or parts held in position | 3MF wouldn't make these toys print any better. What I checked is in [file-formats.md](file-formats.md) |
| No Git LFS | The biggest file is under 7 MB, and plain files are easier to download |

## Layout

    toys/<toy>/
      README.md       what it is, parts, how to print it, what I learned
      toy.yml         the facts: name, status, listing, parts, picture setup
      finished.jpg    the finished toy
      parts/          each STL has a picture with the same name
      fit-test/       small test pieces, when a toy needs them
      photos/         real photos of the printed toy, when I have them
      pictures/       extra 3D renders, like a toy in use
    docs/
      spec.md         this file
      naming.md       naming rules and how Toybox search works
      designing.md    joint numbers, safety checks and the lessons log. Read before designing
      my-gym-lifters.md  what I want from the My Gym lifters, what failed and the sizes
      my-gym-lifter-body.jpg  render of the first one-piece body, for that page
      file-formats.md  why the parts are STLs, and when to use a 3MF
      printing-tips.md  the short version for anyone printing a toy
      printer-problems.md  what to check when a print goes wrong
      cleaning-the-print-head.md  Toybox's steps for plastic stuck around the nozzle
      my-printer.md   facts about my Toybox, what to send support, and repairs
      printer-photos/  real photos of printer problems
      toybox-upload.md  how to fill in the Toybox form, with an example
      all-toys.jpg    group picture, also the GitHub social preview (1280 x 640)
    scripts/
      render.py       makes the pictures
      check.py        checks everything before it goes in

Figurines go one folder deeper, in `toys/toy-figurines/<toy>/`, or `toys/brick-figurines/<toy>/` for blocky brick-style people, with the same files inside. So does everything for the toy gym, in `toys/my-gym/<toy>/`, where each piece is its own toy and people print the ones they want. `toys/my-gym/README.md` is the list of what's there and what to print first, so add new gym equipment to it. The website reads `toys/<toy>/`, so use the longer path there too.

The house kit is bigger, so it has `test-clips/`, `clips/`, `walls/`, `roof/` and `floor/` instead of `parts/`, each with a short README. Its `assembled/` folder is only used for the finished picture. The mini barbell, the sloth, the Girl Lifter and the clip-on space hero have one too, for things like a bar without its supports or arms in a pose. Nobody prints those.

The finger skateboard and half pipe is really a few toys in one, so its `parts/` is sorted into `skateboard/`, `scooter/` and `ramp/`. The first ramp, which didn't hold together, is in `old-ramp/` with its test pieces. It isn't listed in `toy.yml`, so it doesn't go on Toybox or in a release.

## toy.yml

| Field | What it means |
|---|---|
| `name` | Store name. Follows [naming.md](naming.md) |
| `printed` | `true` only if I printed it and it worked |
| `paid` | `true` keeps the STLs out of git. New toys are `false` unless I say to hold one |
| `angle`, `tilt` | Camera angle for the pictures, and how far it looks down. Flat toys need more tilt. A part can have its own |
| `alt` | Describes the finished picture for people who can't see it |
| `description`, `tags`, `special_instructions` | What goes on the Toybox listing |
| `original_source` | Where the design came from. Toybox asks for it |
| `license` | `CC BY-NC 4.0` if `paid` is `false`, `All Rights Reserved` if it's `true` |
| `toybox_pending_url` | Optional. My link to check on a toy I've submitted to Toybox. Blank before I submit it and after it's live |
| `toybox_url` | Optional. The store link. Add it once the toy is live |
| `parts` | Every printable file, with its color. `plate: true` means several pieces in one file |
| `finished` | What's in the finished picture and where each piece sits, in mm. It can borrow a part from another toy, like the squat rack does with the mini barbell |

This is where a toy's status lives. The main README repeats it for people reading on GitHub.

## Pictures

`render.py` uses Blender. Every picture gets the same background and light, with the same margin around the toy, and I look at each one before it goes in. The toy should be easy to recognize at 250 px wide, with no text on it. Renders are always labeled as renders. Real photos will replace them in the READMEs as I take them, with location data stripped first.

CI doesn't render. It's slow, and I want to look at each picture anyway.

## Where held STLs go

Nothing is held right now. If I hold a toy, git ignores its STLs, so they won't be in this repo's history or in a fresh clone. They'd only be in `toys/` on my computer, and `git clean -x` or `-X` would delete them.

The backup is a separate private repo that never goes public. Its `backup.sh` copies the held STLs over and pushes them, and its README says how to get them back. My editable design sources and print notes live there too. It doesn't run by itself, so run it after changing a held toy, a design source or a note. It works when nothing is held too.

## Sharing a toy that's being held

1. Set `paid: false` and `license: CC BY-NC 4.0` in its `toy.yml`.
2. Delete its line in `.gitignore`.
3. Add download links to the main README table and its own parts table, and take out the lines that say the files aren't shared.
4. Run `check.py`.
5. Commit its STLs along with those changes and open a PR. They're already in the toy's folder, git was just ignoring them.

There's no undo once it's public.

## Automation

| File | When it runs | What it does |
|---|---|---|
| `check.yml` | Every PR and every push to `main` | Runs `check.py`: solid files that fit a 70 x 80 x 90 mm printer, pictures, listings, file names, and no STLs for held toys. In CI it can't see the held toys' STLs, so run it at home too |
| `ai-review.yml` | PRs from this repo | One short review comment: blockers first, then a summary, then the issues. The checks and layout are in `.github/review-instructions.md`. From OpenAI or Claude, whichever `AI_REVIEWER` says (below) |
| `release.yml` | A tag like `shark-treasure-box-v1.0` | Zips the STLs, pictures and README into a release. The README's part links open the files in the zip, not the latest ones. Fails if the toy isn't printed, or is held |
| `dependabot.yml` | Monthly | Updates the GitHub Actions |

### Switching the reviewer

The repo variable `AI_REVIEWER` picks who writes the reviews. It's set to `openai` now. To change it:

    gh variable set AI_REVIEWER --body anthropic
    gh variable set AI_REVIEWER --body openai

Each one needs its own secret: `OPENAI_API_KEY` or `ANTHROPIC_API_KEY`. The model names are in `ai-review.yml`.

Next to each model is a "Suggest fixes" line. It's `no` unless the model is as good as Claude Opus or better. With `no`, the review only describes the problems, and I use Opus to work out which ones are real and how to fix them. Check that line whenever you change a model.

## How shredstack.net uses this repo

The [3D printing page](shredstack-3d-printing-page-spec.md) on my site shows these toys without keeping its own copies. It reads two things per toy from `main`, plus the group picture for link previews:

    https://raw.githubusercontent.com/sarahdorich/toy-stack/main/toys/<toy>/toy.yml
    https://raw.githubusercontent.com/sarahdorich/toy-stack/main/toys/<toy>/finished.jpg
    https://raw.githubusercontent.com/sarahdorich/toy-stack/main/docs/all-toys.jpg

Those links only work once this repo is public. After that, renaming or moving a toy's folder, moving `finished.jpg` or `all-toys.jpg`, or renaming a field in `toy.yml` breaks the site, so change both together. A new toy only shows up there once its folder name is added to the list in the site's `src/lib/toy-stack.ts`.

## Keeping the lessons current

| When this happens | Update this |
|---|---|
| A fit is right, too tight or too loose | The numbers in [designing.md](designing.md), and a row in its log if it was a surprise |
| A number changes that people printing a toy would use | [printing-tips.md](printing-tips.md) too |
| The printer or the app causes trouble | [printer-problems.md](printer-problems.md), and a row in the log. Photos go in `docs/printer-photos/`, with location data and anything about my kids taken out |
| The printer gets fixed, updated or replaced | [my-printer.md](my-printer.md). Leave the serial number out |
| It only matters for one toy | "What I learned" in that toy's README |

## What's next

- [ ] Get the printer fixed with [Toybox's steps](cleaning-the-print-head.md), then write down how it went there, in [printer-problems.md](printer-problems.md) and in [my-printer.md](my-printer.md)
- [ ] Confirm the newest version of each of these printed well, since they changed after the first print: the looser volcano, the mushroom roof with the open hole, and the looser false floor
- [ ] Finish printing a whole house, then set `printed: true` on the kit
- [ ] Finish printing the dragon egg and the sleeping cat, then set `printed: true` on each
- [ ] Print the house kit's looser clip test, and pick the best size for each kind of clip on a wall and on a roof piece. Then change the three clip packs and the finished picture to match
- [ ] Print one 2.8 mm heart window wall for the house kit, and check it against a printed plain wall and a test clip before printing the other flat tiles
- [ ] Print one window 4-pack and one roof 4-pack for the house kit. Check the tops of the window panes for drooping, and try a clip on each
- [ ] Print one 45 plate with the bigger hole, and try it on the barbell and the gym floor's peg before printing the rest of the plates
- [ ] Upload the first toy to Toybox with [the runbook](toybox-upload.md), and add the form's exact license choices to it
- [ ] Swap in photos of real prints
- [ ] Go public (list below)
- [ ] Tag the first releases: shark, axolotl and mushroom house
- [ ] Build the page on shredstack.net

### Before it goes public

- [ ] Check the whole git history for held STLs, names, paths from my computer and photo location data
- [ ] Look at the README on a phone and in dark mode
- [ ] Turn on secret scanning, which is free on public repos
- [ ] Upload `docs/all-toys.jpg` as the social preview, and pin the repo on my profile

## Not doing

Git LFS, Docker, pre-commit, a Python package, a docs site, unit tests for the two scripts, a code of conduct, a changelog (releases cover it), a Makefile, or anything that uploads to Toybox or collects data from it.
