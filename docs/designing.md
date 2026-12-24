# Designing a new toy

Read this before you design or change anything. It's every mistake I've already paid for in time and filament, so I don't make it twice.

This is a living document. When a print fails, or a fit surprises me, add a row to [the lessons log](#lessons-log) and fix any rule or number here that turned out wrong.

- Printing someone's toy? You want [printing tips](printing-tips.md).
- Printer acting up? Go to [printer problems](printer-problems.md).

## Before you start

- [ ] The name follows [naming.md](naming.md).
- [ ] The design is my own. No characters or brands. If Toybox has something close, draw a new one with its own shape and details. Don't trace it.
- [ ] Every joint is already in [the numbers](#numbers-for-joints), or it has a test piece planned.
- [ ] I know which part of each joint is quicker to print. That's the one to change if the fit is off.

## Size and shape

- The Toybox bed is 70 x 80 x 90 mm. Design to 65 x 75 x 88 mm, because the app is fussy near the edges.
- One color per print. If a toy needs two colors, it needs two parts.
- No supports. Keep slopes at 45 degrees or steeper, and keep flat ceilings to about 5 mm.
- Each part is one solid, watertight piece, flat on the bed, saved in the direction it prints.
- Save it as an STL. Use a 3MF only if one piece has more than one color, or parts have to stay in an exact position together. [STL or 3MF?](file-formats.md) has the reasons, and what to change before adding the first one.
- Use steps of 0.2 mm for flat toys. That's one layer.
- If two toys share a joint, use the same numbers. Then one fix works for all of them.

## Numbers for joints

**A number only counts for the kind of joint it was tested on.** The house clips need almost no gap. I used that to guess at the box lids, and the first shark was so tight it wouldn't close.

All gaps are per side.

### Lid that pushes onto a ring

The bottom has a raised ring, and the lid has a slot that fits over it. The ring can jam on its inside, its outside and its top, so all three need room.

| | First try, much too tight | Works |
|---|---|---|
| Ring thickness | 1.6 mm | 1.2 mm, with a tapered top and a slightly wider foot |
| Gap outside the ring | 0.12 mm | 0.32 mm |
| Gap inside the ring | 0.23 mm | 0.40 mm |
| Room above the ring | 0.5 mm | 0.7 mm |
| Grip | Ridges in the lid pressing in 0.08 mm | 6 small ridges low on the ring that just touch the lid |

The lid's slot is 1.95 mm wide and 3.5 mm deep. The first 0.6 mm is wider, 2.65 mm, because the first layer spreads.

How it felt on each toy:

| Toy | Result |
|---|---|
| Shark | Just right. The test ring told me before I printed the whole jaw |
| Axolotl, monster chest | Good, a little snug |
| Volcano | Really hard to get on and off. Its ring is only 34 mm across, and a small ring doesn't flex |
| Sleeping cat | Much too tight. I couldn't get the lid all the way on. The basket has a new ring now, not printed yet |
| Dragon egg | Not checked yet. It's round too, so read the next part before printing it |

**Round lids need a smooth ring.** An oval or square lid only goes on one or two ways, so the ridges on the ring and the ridges in the lid always miss each other. A round lid can go on at any turn. Then the lid's ridges miss their dips, and at the worst turn all six hit the ridges on the ring and overlap by 0.2 mm. So on a round box, only one side gets ridges.

The sleeping cat's basket has a smooth ring now, with no ridges and no dips. The six ridges in the lid do the holding. Not printed yet.

| | Size |
|---|---|
| Gap between the ring and the lid's ridges | 0.15 mm. The test rings also have 0.22 and 0.08 |
| Gap outside the ring, between the ridges | 0.35 mm |
| Gap inside the ring | 0.40 mm |
| Wider foot of the ring | 0.4 mm tall, so it stays inside the wide part of the slot |

The dragon egg and the volcano are round and still have ridges on both sides.

**Small rings need a looser fit.** The volcano in this repo now has 0.38 mm outside, 0.42 mm inside, and 3 ridges that stop 0.08 mm short of the lid. [SARAH: have you printed this looser volcano? If you have, say how it fit]

**Corners need extra room.** Printed corners bulge, so the chest's ring has rounder corners than its slot, with up to 0.71 mm there.

**A hollow lid only touches the outside of the ring.** That's the dragon egg. It could feel looser than the others, so its ring is 1.4 mm thick.

### Open socket instead of a slot

The mushroom roof has one wide hole, 35.4 mm across, with a 0.6 mm flare at the bottom and a cone-shaped hollow above it. There's no narrow slot to fill in, it's easy to see in the app, and it used 18% less plastic. Start here for any new round lid that has room for it.

### Sliding lid

0.15 mm was my first number, and I changed it before printing because the shark had just jammed. 0.35 mm slides well and still clicks. The bump that makes the click is 0.55 mm tall. Cut the corners off the end that goes in first, so it starts easily.

### Tray or false floor that lifts out

| | Result |
|---|---|
| 0.35 mm gap, with ribs that touch the walls | Too tight. I could hardly push it up with a pencil |
| 0.45 mm gap, with ribs 0.25 mm from the walls | In the repo now. [SARAH: have you printed this one? If you have, say how it fit] |

If something has to lift out, ribs should guide it and not grip it.

### Clips for 2.5 mm tiles

| Slot | Result |
|---|---|
| 2.85 mm | Loose |
| 2.70 mm | Still loose |
| 2.55 mm | Held, but slipped |
| 2.50 mm with 0.17 mm ridges on each side | The winner |

Small ridges beat a smaller gap. They squash a bit going in, so they still work when a part prints unevenly. Keep holes and raised details at least 9 mm from a tile's edge so the clip has room.

### Axle that snaps in and rolls

Not printed yet. These are my starting numbers from the [finger skateboard](../toys/finger-skateboard-half-pipe-ramp/).

| | Size |
|---|---|
| Axle | 6 mm across |
| Hole it turns in | 6.7 mm, so about 0.35 mm on each side |
| Opening it snaps through | 5.6 mm. The test piece also has 5.4 and 5.8 |
| Springy legs | 1.6 mm thick, with a slit behind each one |

Solid legs worked out to over 200 N to push the axle in, far too stiff for a person. The slits bring it down to about 24 N on paper.

### Puzzle edge that drops together

Not printed yet. It has 0.35 mm on each side, borrowed from the sliding lid, so it needs its own test piece.

### Weight plate that slides on a bar

Not printed yet. These are my starting numbers from the [mini barbell](../toys/mini-barbell-weight-plates/). The other gym toys will use the same plates, so they need the same numbers.

| | Size |
|---|---|
| End of the bar | 8 mm across, with a flat side for printing |
| Hole in the plate | 8.7 mm, so 0.35 mm on each side. The test piece also has 8.5 and 8.9 |
| Middle of the bar | 10 mm across |

### Springy clip on a bar

Not printed yet. It's a split ring with five small pads, so only the pads touch the 8 mm bar.

| | Size |
|---|---|
| Gap between the pads | 7.85 mm. The test piece also has 7.75 and 7.95 |
| Ring | 1.4 mm thick |
| Pads | 1.6 mm tall |
| Split | 3 mm |

On paper it takes about 17 to 22 N to push on and 4 to 8 N to pull off. If the printer runs tight, the ring could stretch far enough to crack after a few uses, so the test piece comes first.

### Springy tail that flicks

Not printed yet. These are my starting numbers from the [jumping cat](../toys/jumping-cat/). You press the end of the tail down to the table and let your finger slip off.

| | Size |
|---|---|
| Tail | 1.2 mm thick, about 22 mm long, 6.6 mm wide at the body and 5 mm at its narrowest |
| Tip | 2 mm thick and 7 mm wide. The extra weight helps it jump |
| How far the tip can go down | 3.4 mm, then the table stops it |
| Gap beside the tail | 1.2 mm, with round ends so it doesn't crack there |
| Body | 1.2 mm thick, with a 1 mm rib under each side so the tail does the bending |
| Back feet | Touch the table 0.7 mm past the tip of the tail, or a push tips the toy over |

On paper it takes about 3 N to press, bends the plastic about 1.3% and jumps about 3 cm. Print it flat, so the layers run along the tail. If it cracks, make the tail longer before you make it thicker.

### Bars that snap off

Bars of 1.2 x 1.0 mm between parts printed solid and had to be cut. The new ones are 0.8 x 0.6 mm and narrow to 0.45 x 0.4 mm right where they meet the part. They're still being tested.

## Test before you print the whole thing

1. **Print the smallest piece that answers the question.** A ring-only slice of the shark's jaw used about 15% of the plastic.
2. **Make it fit the part you already printed.** Then you only reprint one side.
3. **Make 3 or 4 sizes,** marked with raised dots. Start with your best guess.
4. **Test every different shape.** A round ring says nothing about a square one, and a big ring says nothing about a small one.
5. **Try one before a whole sheet.**
6. **When a joint changes, look at every toy that uses it** before printing any more of them.

A good fit goes on with a firm thumb push, sits flat all the way around and comes off by hand. If it takes real force, it's too tight for a kid.

## Little details

- Raised details need to be bigger than you think. On the charms, holes around 2 mm and grooves around 1 mm can partly fill in.
- Charms are 1.8 mm thick: a 1.2 mm base with 0.6 mm of raised detail. The loop has a 3 mm hole and walls 1.7 mm wide.
- Leave at least 2.4 mm between copies on a sheet.
- Look at it at real size in one color. If you can't tell what it is, change the outline first.

## Safety

These are toys for kids, so check this on every design. It isn't a safety test, and nothing here has had one.

- **Nothing thin and sharp where fingers go.** The shark's first teeth were 1.4 to 1.9 mm thick and lined the opening. I worked out that a thumb could snap one off. Now they're at least 3 mm thick, 2 mm tall or less, and rounded.
- **Thicken anything that sticks out.** Horns, ears, fins, wings and gills should be thick at the base with blunt ends. The baby dragon's wings went from 4.2 to 5.6 mm.
- **Remember that layers split.** A tall thin piece breaks across its layers, so it's weakest when it's pushed sideways.
- **Assume small parts.** Anything that fits through a toilet paper tube is a choking hazard. Every listing says "Not for children under 3".
- **Think about how a kid will use it.** The false floor pops up when it's pushed, so the steps say to use the eraser end and keep your face clear.
- **Charms are for hanging up,** not for wearing on a cord around a neck.
- **Don't suggest filling a box** with button batteries, small magnets or loose candy mixed with plastic gems.
- **Tug every piece that sticks out** on the finished print.

## Before a file goes in

- [ ] `python scripts/check.py` passes.
- [ ] I measured the gaps on the exported STLs, not just in the design.
- [ ] The parts don't overlap when the toy is closed.
- [ ] The opening under a lid is there from the very first layer.
- [ ] The README's "What I learned" and the numbers here match the new file.
- [ ] If a part changed after I printed it, I know whether `printed: true` is still right.

## Lessons log

Newest first. "Likely" means I haven't proved it.

| Date | Toy | What happened | Why | What I do now |
|---|---|---|---|---|
| Dec 24, 2026 | Sleeping cat | The lid was much too tight and wouldn't go all the way on | Likely the ridges. The lid is round, so the ridges on the ring and in the lid only miss each other at some turns. The shark is an oval, so it never had this problem | Smooth ring on round boxes, with ridges only in the lid. Check the fit at every turn, not just one |
| Dec 24, 2026 | Jumping cat | The tail stuck out past the back feet, so pushing on it would have tipped the cat over. Caught before printing | A push behind the last foot lifts the front | Back feet reach past the spot you push |
| Dec 24, 2026 | Jumping cat | The first drawing was about 16 minutes on paper, and I wanted 9 or less. Caught before printing | A 1.8 mm body and four chunky feet | Thin the body to 1.2 mm and add ribs. On a small flat toy the solid layers take most of the time |
| Dec 24, 2026 | Reindeer bowl and plate | The plate filled the bed lying flat, so the bowl wouldn't fit with it. Caught before printing | One bed is only 70 x 80 mm | Stand a flat piece on a wide, straight edge behind the other one. Not printed yet, so watch that it stays put |
| Dec 24, 2026 | Reindeer bowl and plate | The bowl's antlers could have snapped into small pieces. Caught before printing | 7 to 8 mm thick with 20 mm of antler above, pushed across the layers | About 10 mm at the bottom of an antler |
| Dec 24, 2026 | Mini barbell | Star clips stretched too far to last. Caught before printing | The ring was too stiff, and it touched the bar all the way around | Thin ring with small pads, so it bends gently |
| Dec 24, 2026 | Mini barbell | Solid clips would have come loose. Caught before printing | The bar has a flat side, so a round ring only grips at some angles | Split the ring so it springs onto the bar |
| Dec 24, 2026 | Mini barbell | The bar could have snapped and left a sharp end. Caught before printing | 6 to 8 mm was too thin in the middle | 10 mm in the middle, and print it lying flat |
| Dec 24, 2026 | Finger skateboard | Wheel clips were much too stiff. Caught before printing | Short, solid legs with no room to bend | Work out the push first. Make snap legs thin and give them a slit to bend into |
| Dec 23, 2026 | Shark | A second jaw came out full of strings, and the ring split off the bowl. The first one was perfect | Likely the printer not pushing out enough plastic. Same file, same filament | Suspect the printer when a file that worked stops working. See [printer problems](printer-problems.md) |
| Dec 23, 2026 | Volcano | Lids were really hard to get on and off | A small ring is stiffer than a big one, and it had the same 6 ridges | Looser gap and 3 ridges on small rings |
| Dec 23, 2026 | Secret box | False floor was very hard to push up | The ribs touched the walls | Ribs guide, they don't grip |
| Dec 22, 2026 | Mushroom house | The slot under the roof wasn't there. It printed flat | Likely supports, which the app turned on by itself. The file was fine | Support set to None every time, and an open socket instead of a slot |
| Dec 22, 2026 | Shark | Lid wouldn't close and was hard to pull apart | I used the clip numbers to guess at a ring | Test each kind of joint. Fix the part that's quicker to print |
| Dec 22, 2026 | Shark, dragon | Teeth and wings could have snapped off. Caught before printing | Too thin across the layers | Check strength before the first print |
| Dec 2026 | House kit | Bars between the wall tiles wouldn't snap | Too thick, so they printed solid | Narrow the bar where it meets the part |
| Dec 2026 | House kit | First clips were loose | The usual advice for gaps was too big for my printer | Test clips first |
