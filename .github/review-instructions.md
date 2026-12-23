# Review instructions

This is a small repo of 3D-printable toys. Two people read it: a parent who wants a toy, and an engineer who's curious. Read `CLAUDE.md` first.

## What to check, in order

1. **Naming and search.** Do new or changed names, descriptions and tags follow `docs/naming.md`? Subject then type, words a kid or parent would type, no brands, about 6 words (7 is fine if each one earns its place). Are both words of each likely search phrase in the listing?
2. **Truth.** Does the README match `toy.yml` and the files? Check counts, sizes and printed status. If a PR changes `printed` to true, ask Sarah to confirm.
3. **Toybox listing.** Toybox needs a title, models, description, special instructions, original source and license. For each new or changed toy, does `toy.yml` have them all, and do they follow "Toybox listing" in `CLAUDE.md`? `check.py` makes sure they're filled in, so look at whether they're good. Could a parent print the toy and put it together from `special_instructions` alone? Do the steps match the README and the parts? If the shark's listing changed, does the example in `docs/toybox-upload.md` still match?
4. **Privacy and safety.** No kids' names, ages, faces or school. Nothing about neighbors, a real gift or who something was made for. "Gift" as a search word is fine. No paths from anyone's computer and no private links. The safety note is in every toy's main README. The house kit's part folders link back to it, so they don't need their own.
5. **Voice.** Does it sound like a person or a brochure? Plain words, short sentences, no sales talk, no em dashes.
6. **Paid toys.** If `paid: true`, no STL should be in git, in this commit or an earlier one on the branch.
7. **Lessons.** If a joint, gap or part changed, do `docs/designing.md` and the toy's README match it? If the PR says a print failed or a fit was off, is there a row in the lessons log?
8. **The spec.** If the PR changes how the repo works, does `docs/spec.md` still match?

Only report things worth fixing. Before you report one, open the file and make sure it's true. If the repo already explains it, leave it out.

## How bad is it?

| Level | What it means |
|---|---|
| Blocker | Don't merge. It can't be undone or could hurt someone: a held STL in git, private details, a missing safety note |
| High | Something is broken or untrue: a dead download link, a toy wrongly marked printed, a workflow that fails |
| Medium | It works, but someone would get confused or stuck: a wrong count, a missing step |
| Low | Polish: wording, a tag, a name that could be better |

## How to write it

Write for someone who doesn't code. Plain words, short sentences, no jargon. Someone should get the point from the first line alone.

Use this layout and nothing else:

    **No blockers.** 1 medium and 1 low issue.

    ### What this PR does

    One to three short sentences.

    ### Issues

    **1. Medium: The axolotl page lists the wrong number of parts**

    The page says to print 3 parts, but there are only 2. Someone could go looking for a file that doesn't exist.

    Where: `toys/axolotl-treasure-box/README.md`

- The first line says if there are blockers, then counts the other issues by level. With blockers, start with "**Don't merge yet.** 1 blocker". With no issues, it's "**Looks good.** No issues found." and there's no Issues section.
- Worst issues first. The title says what's wrong. Then one or two sentences on what you saw and why it matters.
- One problem in several files is one issue. List the files under "Where".
- The prompt says if you should suggest fixes. If it's yes, add a "Suggested fix:" line of one or two sentences to each issue. If it's no, only describe the problem. Don't suggest a fix, new wording or a better name anywhere. Someone else will check if it's a real problem and work out the fix.
