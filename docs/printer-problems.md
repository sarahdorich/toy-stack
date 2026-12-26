# Printer problems

What to check when a print goes wrong. This is from [my own Toybox Alpha 2](my-printer.md), so it isn't a repair guide. [Toybox's help pages](https://maketoys.zendesk.com/hc/en-us) come first. If you're stuck, email support@toybox.com. They answered me the same day!

## Is it the file or the printer?

- **It printed well before and nothing changed:** it's the printer, the filament or a setting.
- **It's the first print of a new design:** it could be either one. Print something small that has worked before. If that comes out badly too, it isn't the design.
- **A slot or hole is filled in:** check that Support is set to None.

Don't just print it again and hope. A small test print costs a few minutes. A failed box costs hours.

## What it looks like

| What I see | Likely reason | Try this first |
|---|---|---|
| A slot or hole is missing underneath | Supports filled it in | Set Support to None in the Build tab, then print again |
| Lots of strings, and layers that split apart | Not enough plastic coming out, from a clog, a tangled roll or bad filament | Check the roll, unload and reload the filament, then print one charm |
| Rough top with gaps between the lines | The same thing, but milder | The same steps, before starting anything big |
| Colored plastic up around the metal block or inside the cover | Plastic leaking or backing up inside | Stop. Unplug it and email Toybox. [What they told me to do](cleaning-the-print-head.md) |
| A little plastic on the very tip | Normal drips | [Toybox's steps for the tip](https://maketoys.zendesk.com/hc/en-us/articles/25305833207828-My-print-or-a-bit-of-printer-food-is-stuck-to-the-tip-of-the-nozzle) |
| One edge fits tighter than the others | The first layer spread out a bit | A few strokes with a nail file |
| A few thin hairs | Normal | Pull them off |

## Check the settings

- **Support** can turn itself on. The app ticks "Enable supports" when it thinks a toy needs them. It may not ask again when you edit a saved toy, so look in the **Build** tab.
- **A saved toy in the app keeps the old file.** When a part changes in this repo, delete the old one in the app and import the new one.
- **Size** should be 100%, with nothing rotated.
- **Print Speed** closer to Quality is worth a try on thin rings and small details.

## Check the filament

- Unwind a little by hand. It shouldn't catch or cross over itself.
- Unload and reload it, and watch it come out. You want a smooth, steady line. Thin, curling or sputtering plastic, or a clicking sound, can mean a clog.
- A pack of high-speed PLA from another brand printed poorly on mine. I'm sticking with Toybox filament. If you try another kind, print a charm before a box.

## Look at the print head between big prints

With the printer off and cool, look up under the cover. The metal tip should stick out clean. Plastic up around the block, near the wires or behind the lightning bolt is a reason to stop.

## Stop and unplug it if

- Plastic is wrapped around the block or touching the wires
- You smell burning or see smoke
- A wire looks bare or melted

Let it cool all the way. **Don't pull, cut or heat plastic that's near the wires unless Toybox tells you to.** Take photos and email them first. [What to send](my-printer.md#what-to-send-toybox) has the list. The nozzle gets very hot, so this is a job for a grown-up.

## What happened to mine

**Dec 23, 2026. Fixed on Dec 24.**

- A shark jaw came out stringy, and its ring split off. The same file had printed perfectly the day before with the same Toybox filament.

  ![Photo of a light blue shark jaw with loose strings crossing the bowl, and its ring split off](printer-photos/stringy-shark-jaw.jpg)

- A long-neck dinosaur charm printed right after that. It held together, but the top was rough, with gaps between the lines.
- Under the cover there was blue on both sides of the metal block, against the wires and up inside. It's the same color as the filament. The tip itself was clean.

  ![Photo looking up under the print head cover, with blue on both sides of the metal block and a clean brass tip](printer-photos/blue-around-print-head.jpg)

- My best guess is that plastic leaked inside, so less of it came out of the tip. It could also be torn blue insulation, so I'm looking closely before I pull on anything.
- I stopped printing and emailed Toybox. They said to warm the nozzle and pull off the extra filament with pliers. The steps are in [cleaning the print head](cleaning-the-print-head.md). I haven't tried it yet.

[SARAH: what fixed it?]
