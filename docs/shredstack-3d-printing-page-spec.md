# Spec: add 3D printing to shredstack.net

Paste this into a Claude Code session opened in `shredstack/shredstack-site`. Last checked against both repos: Dec 23, 2026.

## Check this first

`sarahdorich/toy-stack` has to be public, with everything merged to `main`. The page links to it and loads its toys and pictures from it. Run this:

    curl -s -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/sarahdorich/toy-stack/main/toys/shark-treasure-box/toy.yml

If it doesn't print `200`, stop and tell me. Don't work around it with a token or copied files.

## Why

I'm a creator (or applying to be one) on Toybox under the name **ShredStack Toys**, with this site as my website. Right now it says nothing about 3D printing. Someone from Toybox, or a parent who clicks through, should land on a page that shows real toys, says who I am, and links to the files.

This page isn't needed before I send the Toybox form. It makes the link worth clicking.

Read `CLAUDE.md` and `docs/README.md` first and follow them. Start from the latest `main`. Branch: `sd-3d-printing-YYYYMMDD`.

## Defaults

Use these unless I say something different. No need to wait for me.

- Show all ten toys, in the order of the `toy-stack` README.
- My Toybox profile is `https://www.make.toys/creator-profile/ShredStack%20Toys/`. Leave its button off (section 1) until my first toy is live there.
- There are no photos of finished toys yet, so the page uses the renders.

## 1. New page: `/3d-printing`

File: `src/app/3d-printing/page.tsx`. Server component, same look as `/projects`: `section-container`, `card`, `text-gradient-rainbow`, `btn-primary`, `btn-secondary`.

Use `buildMetadata` with:

- **title:** `3D-Printable Toys for Kids`
- **description:** `Treasure boxes, puzzle boxes and building kits I design and print at home with my kids. Sized for the Toybox and other small 3D printers.`
- **path:** `/3d-printing`

Sections, top to bottom:

1. **Heading and intro.** Two or three sentences in my voice. Use this:
   > I design 3D-printable toys and print them at home with my kids. Everything here is sized for our Toybox, a small 3D printer made for kids, and made to print with no supports.
2. **Two buttons:** "See the toys on GitHub" to `TOY_STACK_URL`, and "See them on Toybox", shown only when `TOYBOX_PROFILE_URL` isn't empty. The first one doesn't say "Get the files" because each toy has its own link for that.
3. **Toy grid.** Picture, name, status, one line, and links. Say "Get the files" only for toys with `paid: false`. The others link to their page as "See the toy", because their files aren't shared yet. One column on phones, two or three on bigger screens.
4. **How we make them.** Short, and only what the `toy-stack` README says under "How I make these": I come up with the ideas, design them with help from Claude, then print and test them at home with my kids. When a lid doesn't fit, I print a small test ring, change one number and try again.
5. **Safety note.** Not for children under 3, small parts, home designs that haven't been safety tested.
6. **Small line at the bottom:** Not affiliated with Toybox.

Don't add a store, filters, a 3D viewer, a sign-up form or a detail page per toy. The repo has the details.

## 2. Data: read it from `toy-stack`

`toy-stack` is the only copy of names, descriptions, statuses and pictures. **Don't copy any of them into this repo.** The one thing this site keeps is which toys to show and in what order.

File: `src/lib/toy-stack.ts`

```ts
const REPO = "sarahdorich/toy-stack";
const RAW = `https://raw.githubusercontent.com/${REPO}/main`;
export const TOY_STACK_URL = `https://github.com/${REPO}`;
export const TOYBOX_PROFILE_URL = ""; // add my profile link once a toy is live there

// Folder names in toy-stack, in the order they show up on the page.
const TOY_IDS = [
  "shark-treasure-box",
  "axolotl-treasure-box",
  "mushroom-house-treasure-box",
  "secret-compartment-puzzle-box",
  "dragon-egg-treasure-box",
  "monster-treasure-chest",
  "sleeping-cat-treasure-box",
  "dinosaur-volcano-treasure-box",
  "charms",
  "clip-and-build-house-fort-kit",
];
```

For each id, fetch `${RAW}/toys/<id>/toy.yml` and parse it with the `yaml` package, which is already installed:

| On the page | From `toy.yml` |
|---|---|
| Name | `name` |
| One line | `description` |
| Alt text | `alt` |
| Status | `printed` and `paid`: "Ready to print" if it's printed and shared, "Printed at home" if it's printed but held, "In progress" if it isn't printed yet |
| "Get the files" or "See the toy" | `paid` (`true` means the files aren't shared) |
| Toybox link | `toybox_url`, when it isn't empty |

- Use `fetch(url, { next: { revalidate: 3600 } })`, so a change in `toy-stack` shows up within about an hour with no deploy here. Set `export const revalidate = 3600` on the page too.
- Check each file with a small `zod` schema, which is also installed. `name`, `description` and `alt` are text that can't be empty. `printed` and `paid` are booleans, and `false` is a real value, not a missing one. A blank `toybox_url` comes through as `null`, so use `.nullish()`. Ignore the other fields.
- **On the live site,** throw if a fetch isn't OK or a file doesn't pass. Next.js keeps serving the last good page, which beats a page with a hole in it.
- **During a build, don't throw.** There's no last good page yet, so one failed request to GitHub would stop the whole site from deploying. When `process.env.NEXT_PHASE === "phase-production-build"`, log the error and return `null`. The page then shows everything but the grid, with one line in its place that links to `TOY_STACK_URL`. It fills itself in once the hour is up and someone visits. Both ways were tested on Next.js 15.5: throwing failed the build, and this version recovered by itself.
- Link each toy to `${TOY_STACK_URL}/tree/main/toys/<id>`.
- Search engines can find this page even though Toybox search can't see it, so use the full toy names as headings (`h3`, under an `h2` for the grid), not just as text on a picture.

## 3. Pictures

- Load each one from `${RAW}/toys/<id>/finished.jpg` with `next/image`. They're all 1200 x 900. Set `sizes` to match the grid, so phones don't download big ones. Nothing goes in `public/`.
- Allow that one repo in `next.config.ts`. There's no `images` setting there yet:

```ts
images: {
  remotePatterns: [
    { protocol: "https", hostname: "raw.githubusercontent.com", pathname: "/sarahdorich/toy-stack/main/**" },
  ],
},
```

- The pictures are renders for now, so say so once on the page: "Pictures are 3D renders, not photos." Change that line when real photos go into `toy-stack`.
- For the share image, pass `${RAW}/docs/all-toys.jpg` to `buildMetadata` as `ogImage`, with `ogImageAlt`. It's 1280 x 640, close enough to the 1200 x 630 that `buildMetadata` declares.

## 4. Link it from the rest of the site

| Where | Change |
|---|---|
| `src/data/projects.ts` | Add the entry below, near the top of the personal projects |
| `src/app/page.tsx`, "Beyond the Code" | Swap the "Adventure Seeker" tile for `3D Printing`, linked to `/3d-printing`, with a toy emoji like 🧸. That tile has no link and says the least, and swapping keeps the grid at 8. |
| `src/components/home/PathCards.tsx`, "I'm a parent / PTA" | Add `3D-printed toys` to `/3d-printing`. This can make 4 links, so update the "2–3 links" comment. |
| `src/data/pages.ts` | Add `/3d-printing` (monthly, 0.7) and update `lastModified` for `/`, `/projects`, `/about` and `/links`. The sitemap reads this file. |
| `src/components/Footer.tsx` | Add "3D Printing" to the navigation list |
| `src/app/links/page.tsx` | Add "3D-Printed Toys" to `SITE_LINKS` |
| `src/app/about/page.tsx`, "What I'm Working On" | Add one bullet about designing and printing toys with my kids |
| `src/app/projects/page.tsx` | Add Toy Stack to the metadata description |
| `src/app/llms.txt/route.ts` | Add 3D-printable toys to the intro sentence, and a `/3d-printing` line under "Optional". The project shows up in its list by itself, but links to `/projects`. |

**Leave the top navigation alone.** It already has 9 links.

Project entry:

```ts
{
  id: "toy-stack",
  name: "Toy Stack",
  description:
    "3D-printable treasure boxes, puzzle boxes, charms and building kits for kids, designed for small printers like the Toybox.",
  longDescription:
    "Toys I design and print at home with my kids. Every design is made to print without supports on a 70 x 80 mm bed, and a script checks that each file is solid and fits the printer before it's published.",
  techStack: ["3D Printing", "Python", "Blender", "GitHub Actions"],
  category: "personal",
  featured: true,
  status: "Active",
  gradient: "from-rainbow-orange to-rainbow-pink",
  githubUrl: "https://github.com/sarahdorich/toy-stack",
},
```

Leave `liveUrl` out. The card would label it "View App", which is wrong here.

## 5. Docs and tests

- Write `docs/3d-printing.md`, a short page on how this works: where the data comes from, what happens when GitHub is down, and how to add or reorder toys. Add its row to the table in `docs/README.md`. The feature is small, so it doesn't need a folder.
- Split the parsing into a function that takes the text of a `toy.yml`, and test it in `tests/toy-stack/parse.test.ts`. `npm test` only finds files exactly one folder down. Use a made-up toy, not a copy of a real one. Cover a good file, `printed: false`, a blank `toybox_url`, a missing field and the three statuses.

## 6. Copy rules

- First person, warm, direct, plain words, like the rest of the site.
- No kids' names, ages or faces, and nothing about neighbors or gifts.
- Don't call something printed or tested unless `toy.yml` says so.
- Don't say the toys are "on Toybox" until they are. "Designed for the Toybox" is fine.
- Don't make up stories or facts. Use `<SarahTodo>` for anything only I know. It's hidden in production, so the page has to read well without it.

## 7. Check before the PR

- [ ] No toy descriptions or pictures are copied into this repo, and no toy names besides the folder names in `TOY_IDS`
- [ ] `npm run lint` and `npm test` pass, and the build works
- [ ] The build still works when the toys can't load. Change `REPO` to a name that doesn't exist, clear `.next`, build, then change it back
- [ ] Toys with `paid: false` say "Get the files", which is all of them right now. Any with `paid: true` say "See the toy"
- [ ] `/3d-printing` looks right at 375 px wide and on desktop
- [ ] Headings are in order, links work by keyboard, and pictures have alt text
- [ ] Every GitHub link opens while signed out
- [ ] `/3d-printing` is in `sitemap.xml`, and the share image shows up
- [ ] The home page still has 8 "Beyond the Code" tiles
- [ ] All the pictures load on a Vercel preview, not just locally

One PR. Finish with the commit and PR messages the way `CLAUDE.md` asks, plus a list of any `SarahTodo` items left.

## After it's live

I'll do these myself:

1. Set the `toy-stack` website field to `https://www.shredstack.net/3d-printing`.
2. If Toybox lets me edit my creator profile, change the website to that same link.
3. Add Toybox links to each `toy.yml` in `toy-stack` as toys get approved. The page picks them up by itself.
