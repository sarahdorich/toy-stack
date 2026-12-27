# Uploading a toy to Toybox

How I get a toy from this repo onto Toybox. Everything the form asks for is already in the toy's `toy.yml`, so it's mostly copy and paste.

## Before you start

- [ ] `toy.yml` says `printed: true`
- [ ] `toy.yml` says `paid: false`. If it says `true`, read [Toys I'm holding](#toys-im-holding) first
- [ ] `python scripts/check.py` has no problems for this toy
- [ ] The files I printed are the same ones in `parts/`. If a part changed after that, print it again first

## Fill in the form

Open the toy's `toy.yml` next to the [add a toy page](https://www.make.toys/creator-portal/add-toy).

| On the form | Copy from `toy.yml` |
|---|---|
| Title | `name` |
| Model(s) | Upload every STL listed under `parts` |
| Description | `description` |
| Special instructions | `special_instructions` |
| Original source | `original_source` |
| License | `license`. Pick the matching choice from [the table below](#license) |

If it asks for tags, use `tags`. If it asks for a picture, use a photo of a real print. If you only have `finished.jpg`, say it's a 3D render.

The app may offer to turn on supports when you add a model. Untick that every time.

The print time on the listing adds up every model, spares too. The reindeer bowl and plate take 2:50 together, but the listing says 5:38 because of the two spares.

Read it all once more, then submit. Toybox looks at every toy before it goes up, and tells you why if it says no.

## Toys that go together

Each figurine gets its own listing, so people can search for it. To help them find the rest:

- End every description in the set with the same phrase, like "Part of my Tree House Friends set."
- Add a photo of the figurine in the tree house. It fits figures up to about 1 1/4 inches tall.
- With three or four in a set, ask support@toybox.com about a collection.

## After you submit

Copy the link from the address bar into `toybox_pending_url` in the toy's `toy.yml`. It ends in `?pendingId=` and an ID. I haven't found a page on Toybox that lists the toys I've submitted, so this is how I get back to one to check on it.

## After it's live

Paste the toy's store link into `toybox_url` in its `toy.yml`, clear `toybox_pending_url` and commit it.

If a part changes later, the listing still has the old file. Update it on Toybox too.

## Original source

This asks **where the design came from**.

| The toy | What to put |
|---|---|
| I designed it myself | `My own design, https://www.shredstack.net` |
| I changed someone else's design | A link to their page, their name and their license |

Every toy here is my own design, so it's always the first one. If the box only takes a link, use `https://www.shredstack.net`. Don't use a link to this repo while it's private, because nobody else can open it.

If I ever start from someone else's design, their license has to allow sharing a changed version. Look for "ND" or "All Rights Reserved". Either one means no, unless they give me permission.

## License

This says **what other people may do with my design**. It doesn't limit me. It's still mine.

| `toy.yml` says | Pick this on the form | What it means |
|---|---|---|
| `CC BY-NC 4.0` | CC Attribution Non-Commercial Share alike | Print it, share it and change it with credit to me, but don't sell it. Changed versions keep the same license |
| `All Rights Reserved` | All Rights Reserved | Nobody can share, change or sell it without asking me |

**For a toy I share, pick CC Attribution Non-Commercial Share alike.** The form doesn't have plain CC BY-NC, and this is the closest one. The form starts on **CC Share Alike**, which lets people sell it, so change it every time.

Some choices look almost the same:

- **CC BY** and **CC BY-SA** let people sell it.
- **CC0** or **Public Domain** gives up all my rights.
- **CC BY-NC-ND** doesn't let people share a changed version.
- **CC BY-NC-SA** makes people use the same license on their changed version.

These are all the choices on the form, checked on Dec 27, 2026. All Rights Reserved isn't one of them, so ask Toybox before uploading a toy that needs it. I can't take a Creative Commons license back from people who already have the file.

- CC Share Alike
- CC No derivatives
- CC Attribution
- CC Non-Commercial Share Alike
- CC Non-Commercial No Derivatives
- CC Attribution Non-Commercial No derivatives
- CC Attribution Non-Commercial Share alike

## Toys I'm holding

I share toys by default, so `paid: true` means I chose to hold this one. Putting it on Toybox is sharing it, so decide that first.

- **I might want to sell it:** don't upload it yet. Ask Toybox how paid toys work first.
- **I'm sharing it everywhere:** follow [the steps in the spec](spec.md#sharing-a-toy-thats-being-held). Its license changes to `CC BY-NC 4.0`.
- **I want it on Toybox, but not the files here:** leave `paid: true` and pick All Rights Reserved.

## Example: Shark Treasure Box

It's printed and shared, so it's ready to go. This is the whole form, copied from [its toy.yml](../toys/shark-treasure-box/toy.yml).

**Title**

    Shark Treasure Box

**Model(s)**, both from `toys/shark-treasure-box/parts/`

    jaw.stl
    lid.stl

**Description**

    A shark that opens up to hide your treasure! Push the lid on to close its toothy mouth. Great for coins, wrapped candy or a small gift.

**Special instructions**

    Print each part at 100% size, in the direction it loads, with Support set to None. Use one color per print. Print the jaw first, then the lid. Push the lid straight down onto the jaw. It doesn't screw on. Pull it straight up to open. Not for children under 3, small parts.

**Original source**

    My own design, https://www.shredstack.net

**License**

    CC Attribution Non-Commercial Share alike
