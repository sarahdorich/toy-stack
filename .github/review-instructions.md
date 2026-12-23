# Review instructions

This is a small repo of 3D-printable toys. Two people read it: a parent who wants a toy, and an engineer who's curious. Read `CLAUDE.md` first, then check these in order.

1. **Naming and search.** Do new or changed names, descriptions and tags follow `docs/naming.md`? Subject then type, words a kid or parent would type, no brands, about 6 words. Are both words of each likely search phrase in the listing? If not, suggest up to three better options and the search words each one adds.
2. **Truth.** Does the README match `toy.yml` and the files? Check counts, sizes and printed status. If a PR changes `printed` to true, ask Sarah to confirm unless the PR says it was printed.
3. **Privacy and safety.** No kids' names, ages, faces or school. Nothing about neighbors, gifts or who something was made for. No paths from anyone's computer and no private links. The safety note is in every toy README.
4. **Voice.** Does it sound like a person or a brochure? Plain words, short sentences, no sales talk, no em dashes.
5. **Paid toys.** If `paid: true`, no STL should be in git, in this commit or an earlier one on the branch.

Also check that `docs/spec.md` still matches if the PR changes how the repo works.

Post only things worth fixing, each with the file and what to change. "Looks good" is a complete review.
