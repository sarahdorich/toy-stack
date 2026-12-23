# Spec: add 3D printing to shredstack.net

Paste this into a Claude Code session opened in `shredstack/shredstack-site`. **Do this after `sarahdorich/toy-stack` is merged to `main` and public.** The page links to it and loads its pictures from it, and neither works while it's private.

## Why

I'm a creator (or applying to be one) on Toybox under the name **ShredStack Toys**, with this site as my website. Right now it says nothing about 3D printing. Someone from Toybox, or a parent who clicks through, should land on a page that shows real toys, says who I am, and links to the files.

This page isn't needed before I send the Toybox form. It makes the link worth clicking.

Read `CLAUDE.md` first and follow it. Branch: `sd-3d-printing-YYYYMMDD`.

## Need from me first

- Which toys to show, and in what order. Default: all ten, in the order of the `toy-stack` README. A toy is labeled "In progress" until its `toy.yml` says `printed: true`
- Toybox links, if any are live yet
- A photo of a real print, if I have one

## 1. New page: `/3d-printing`

File: `src/app/3d-printing/page.tsx`. Server component, same look as `/projects`: `section-container`, `card`, `text-gradient-rainbow`, `btn-primary`, `btn-secondary`.

Use `buildMetadata` with:

- **title:** `3D-Printable Toys for Kids`
- **description:** `Treasure boxes, puzzle boxes and building kits I design and print at home with my kids. Sized for the Toybox and other small 3D printers.`
- **path:** `/3d-printing`

Sections, top to bottom:

1. **Heading and intro.** Two or three sentences in my voice. Starting point:
   > My kids kept asking for toys that don't exist, so we started making them. Everything here is designed to print on our Toybox, a small 3D printer made for kids, with no supports and no glue.

   Check with me that this is true before it ships.
2. **Two buttons:** "Get the files on GitHub" to `https://github.com/sarahdorich/toy-stack`, and "See them on Toybox", shown only when a profile link exists.
3. **Toy grid.** Picture, name, one line, and links. Say "Get the files" only for toys with `paid: false`. The others link to their page as "See the toy", because their files aren't shared yet. One column on phones, two or three on bigger screens.
4. **How we make them.** Short: idea, design, small test print, fix, print the real one. Say I design with help from Claude. This site is already open about how things are built, and it's a good story.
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
  "mini-dinosaur-and-animal-ornaments",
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

- Use `fetch(url, { next: { revalidate: 3600 } })`, so a change in `toy-stack` shows up within about an hour with no deploy here.
- If a fetch fails or any field but `toybox_url` is missing, throw. Next.js keeps serving the last good page, which beats a page with a hole in it.
- Link each toy to `${TOY_STACK_URL}/tree/main/toys/<id>`.
- Search engines can find this page even though Toybox search can't see it, so use the full toy names as headings (`h2` or `h3`), not just as text on a picture.

## 3. Pictures

- Load each one from `${RAW}/toys/<id>/finished.jpg` with `next/image`. They're all 1200 x 900. Nothing goes in `public/`.
- Allow that one repo in `next.config.ts`:

```ts
images: {
  remotePatterns: [
    { protocol: "https", hostname: "raw.githubusercontent.com", pathname: "/sarahdorich/toy-stack/main/**" },
  ],
},
```

- The pictures are renders for now, so say so once on the page: "Pictures are 3D renders, not photos." Change that line when real photos go into `toy-stack`.
- For the share image, pass `${RAW}/docs/all-toys.jpg` to `buildMetadata` as `ogImage`, with alt text. It's 1280 x 640, close enough to the 1200 x 630 that `buildMetadata` declares.

## 4. Link it from the rest of the site

| Where | Change |
|---|---|
| `src/data/projects.ts` | Add the entry below, near the top of the personal projects |
| `src/app/page.tsx`, "Beyond the Code" | Swap the "Adventure Seeker" tile for `3D Printing`, linked to `/3d-printing`. It's the only generic tile with no link, and swapping keeps the grid at 8. |
| `src/components/home/PathCards.tsx`, "I'm a parent / PTA" | Add `3D-printed toys` to `/3d-printing`. This can make 4 links, so update the "2–3 links" comment. |
| `src/data/pages.ts` | Add `/3d-printing` (monthly, 0.7) and update `lastModified` for `/`, `/projects`, `/about` and `/links`. The sitemap reads this file. |
| `src/components/Footer.tsx` | Add "3D Printing" to the navigation list |
| `src/app/links/page.tsx` | Add "3D-Printed Toys" to `SITE_LINKS` |
| `src/app/about/page.tsx`, "What I'm Working On" | Add one bullet about designing and printing toys with my kids |
| `src/app/projects/page.tsx` | Add Toy Stack to the metadata description |
| `src/app/llms.txt/route.ts` | Add 3D-printable toys to the intro sentence. The project shows up in the list by itself. |

**Leave the top navigation alone.** It already has 9 links.

Project entry:

```ts
{
  id: "toy-stack",
  name: "Toy Stack",
  description:
    "3D-printable treasure boxes, puzzle boxes and building kits for kids, designed for small printers like the Toybox.",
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

Leave `liveUrl` out. The card would label it "View App", which is wrong here. Check that the description of the script matches what `toy-stack` really does.

## 5. Copy rules

- First person, warm, direct, plain words, like the rest of the site.
- No kids' names, ages or faces, and nothing about neighbors or gifts.
- Don't call something printed or tested unless `toy.yml` says so.
- Don't say the toys are "on Toybox" until they are. "Designed for the Toybox" is fine.
- Don't make up stories or facts. Use `<SarahTodo>` for anything only I know. It's hidden in production, so the page has to read well without it.

## 6. Check before the PR

- [ ] No toy names, descriptions or pictures are copied into this repo
- [ ] `npm run lint` and `npm test` pass, and the build works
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
