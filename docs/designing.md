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
- Put small parts of the same color on one plate, as many of each as the toy needs, with the test piece too if it fits. Leave about 6 mm between them. Keep the single files for printing one again.
- No supports. Keep slopes at 45 degrees or steeper, and keep flat ceilings to about 5 mm.
- Each part is one solid, watertight piece, flat on the bed, saved in the direction it prints.
- Save it as an STL. Use a 3MF only if one piece has more than one color, or parts have to stay in an exact position together. [STL or 3MF?](file-formats.md) has the reasons, and what to change before adding the first one.
- Use steps of 0.2 mm for flat toys. That's one layer.
- Make a little figure one piece: body, head, hair, ears, eyes and feet. Gluing one together from small pieces didn't work.
- If a hole or groove opens right on the bed, start it wider there. The first layer spreads into it.
- If two toys share a joint, use the same numbers. Then one fix works for all of them.

## Numbers for joints

**A number only counts for the kind of joint it was tested on.** The house clips needed almost no gap to hold. I used that to guess at the box lids, and the first shark was so tight it wouldn't close.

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
| 2.50 mm with 0.17 mm ridges on each side | Holds, but really hard to push on, especially on the roof pieces. Too tight for a kid |

A new test has all three kinds of clip in four sizes. Not printed yet.

| | First clips, too tight | New test |
|---|---|---|
| Slot | 2.50 mm | 2.90 mm, so a 2.8 mm tile goes all the way in |
| Space between the ridges near the mouth, which do the gripping | 2.16 mm | 2.10, 2.25, 2.40 and 2.55 mm, for 1 to 4 dots |
| Space between the ridges deeper in | 2.16 mm | 2.75 mm. They just keep the tile steady |
| Way in | Square edges | A gentle slope from the mouth to the first ridge |
| Bottom of the slot | Straight down to the bed | 0.3 mm wider on each side for the first 0.4 mm |
| Arms | 1.6 mm thick | 1.4 mm thick, so the outside is the same size |
| Roof peak clip | Solid underneath, so only the top arm bends | Open underneath, so both arms bend |

On paper, the first peak clip gripped a 2.5 mm tile about 5 times as hard as the first straight one. Now all three kinds are about the same. A 2.8 mm tile in the 1 dot size bends the arms about 1.9%, over the 1.5% limit, so start with 4 dots and don't force it.

**Grip near the mouth of a slot.** An arm hardly bends close to where it's attached, so a ridge back there just jams.

**A tile that prints flat comes out thinner than one that prints standing up.** The house kit's heart window and door were 2.5 mm in the file, the same as the plain wall packs, and still came out thinner. Flat tiles are 2.8 mm now, 14 layers, and not printed yet. The packs are still 2.5 mm. 2.8 is my best guess, not a measurement, so try a clip on one tile first. If the best clip for the walls is too tight on these, go to 2.6.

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

### Wheel that spins on an axle

It's on the scooter that goes with the [half pipe](../toys/finger-skateboard-half-pipe-ramp/).

| | First try, printed, didn't turn well | Now, new axle not printed yet |
|---|---|---|
| Wheel | 14 mm across | 13 mm across |
| Axle | 6 mm | 2.8 mm. It was 3.2, and that was too tight for the deck |
| Hole in the wheel | 6.7 mm | 4.1 mm |
| Room beside the wheel | 0.4 mm all the way out to the rim | 0.4 mm in the middle, 0.8 mm at the rim |
| Slot the wheel sits in | Straight down to the bed | Flared at the bottom, so a spread first layer can't rub |

**Keep the axle thin next to the wheel.** The first axle was almost half as wide as its wheel, so the wheel likely slid when it should have rolled. The skateboard's wheels haven't been printed yet. They're 11 mm on a 6 mm axle, so they may drag too.

**Close the far end of the axle holes.** A pencil poked in from there could snap the axle.

### Rail with two axles that clicks in

One rail holds both of the scooter's axles, and two springy legs in the middle click through the deck. I printed the first one. The legs fit fine, but the axles were way too tight to go in.

| | First try, axles much too tight | Now, not printed yet |
|---|---|---|
| Holes in the deck for the axles | 3.9 mm with a flat top | The same, so it fits a deck I've already printed |
| Axles | 3.2 mm | 2.8 mm, with longer pointed tips |
| Room beside each axle | 0.35 mm | 0.55 mm |
| Room over each axle, under the flat top | 0.25 mm | 0.45 mm |
| Springy legs | 1.8 mm thick, fit fine | The same |
| Catches | 0.95 mm | The same |

Only the legs should click. The axles should slide in with no push.

**Don't go thinner than 2.8 mm in these holes.** On paper a 2.8 mm axle holds about twice a 75 N push on a wheel, down from 3 times. At 2.5 mm it drops to 1.6 times, and I want at least 2. If 2.8 is still tight, open up the holes in the deck.

### Stem that clicks into a socket

Not printed yet. It's the same scooter's handlebar.

| | Size |
|---|---|
| Stem | 10.4 x 8 mm |
| Socket | 10.9 x 8.4 mm and 12 mm deep, so 0.2 to 0.25 mm on each side |
| Springy legs | About 1.15 mm thick |
| Catches | 0.58 mm on each side |

On paper it takes about 23 N to push in, or 52 N if the printer runs tight. Then the legs bend about 1.6%, a bit over the 1.5% limit, so it's meant to go in once and stay.

### Puzzle edge that drops together

| Gap on each side | Result |
|---|---|
| 0.2 mm, on a floor made in two halves | Wouldn't go together. I had to cut the plastic back and hammer it, and it still only kind of fits |
| 0.35 mm, on the [half pipe](../toys/finger-skateboard-half-pipe-ramp/) | Goes together, but it's loose and not snug at all. That was the test piece in one printed ramp half |
| 0.2 mm, on the half pipe's second half | Goes together, on an edge that prints standing up. It still didn't hold, because the hooks were too small |
| 0.25, 0.3, 0.35 and 0.4 mm | Not printed yet. All four are pockets in one small test block, with one loose tab to try in each |

Likely the first layer made it worse, because both bottom edges were sharp and it spreads there. On the test, the lowest 0.4 mm of the tab is pulled in and the pocket starts 0.4 mm wider.

The floor had two flared tabs, 6 mm tall, that go up into pockets under the other half. It only goes together one way: the half with the pockets drops straight down over the tabs. It can't slide in from the side, so the steps have to say that.

### Tabs with springy sides that drop together

It's on the big gym floor for the [squat rack](../toys/my-gym/squat-rack-lifting-platform/), and it replaced that floor's first joint, the 0.2 mm one above. I printed one tab and tried it in three pockets. The full floor isn't printed yet.

| Room around the tab, on each side | Result |
|---|---|
| 0.36 mm | Not picked |
| 0.3 mm | The winner, on the floor now |
| 0.24 mm | Not picked |

The rest of its sizes:

| | Size |
|---|---|
| Tabs | 2 on one half, 11 mm long, 10 mm wide at the seam and 17 mm at the end, 6.4 mm tall |
| Springy sides | 2.2 mm thick, with a 1 mm slit behind each one. The middle stays solid, so they can't bend too far |
| Ridges | One on each springy side, 0.4 mm, leaning in toward the top so the grip comes at the end |
| Slope on top of the tabs | 1.8 mm, with a matching one inside the pockets |
| Room above the tabs | 0.9 mm, because the pocket's flat roof can sag |
| Bottom edges | Beveled 0.5 to 0.6 mm on both halves, and all along the seam |

On paper it takes about 23 N to press together, or 54 N if the printer runs tight. If it runs loose, it goes together but doesn't grip. The sides bend about 0.6%, or 1.2% if it's tight.

A solid tab has to be right within about 0.05 mm, and my printer can't promise that. Give the extra plastic somewhere to go.

### Little hooks on a puzzle edge

**Don't count on little hooks.** The half pipe's were 3 x 3 mm posts that printed standing up. They came out sunken or missing, and they only caught in one direction.

### Hook that runs the whole width

Not printed yet. It replaced the puzzle edge on the [half pipe](../toys/finger-skateboard-half-pipe-ramp/). It's drawn from the side, so it prints as straight walls. One half hooks up and the other hooks down.

| | Size |
|---|---|
| Hook | 3 mm thick and 2 mm tall, in a 5 mm floor |
| Lean | 15 degrees, so pulling the halves apart presses them together |
| Gap on each face | 0.12 mm. The looser one is 0.18 |
| Ridges | 3, each 0.2 mm tall, to take up the rest |
| Ends | Closed, so the halves can't slip sideways |

### Clamp that pushes onto a ramp

Not printed yet. A pair of these goes over the seam on the open sides of the half pipe. The jaw underneath follows the curve, so the halves can't pull apart.

| | Size |
|---|---|
| Room under the ramp | About 0.01 mm |
| Room on top, under the springy fingers | 0.05 mm |
| Ridges on the fingers | Press in 0.25 mm. The looser pair is 0.15 |

### Post, peg or mat that gets glued into a hole

The glue does the holding, but a part still has to stand up straight while it dries.

| | Gap on each side | Result |
|---|---|---|
| Square rack feet, 7.6 mm in an 8.4 mm hole | 0.4 mm | Way too loose, and the rack leaned forward. The floor had been cut and hammered, so some of that is likely the floor |
| Square rack feet, 7.8, 8.0, 8.1 and 8.2 mm in the same hole | 0.3, 0.2, 0.15 and 0.1 mm | Not printed yet. A short stick with 8.0 at one end and 8.2 at the other is enough to pick between them |
| Flat mat that drops into a floor | 0.4 mm | Not printed yet |
| Round pegs, 4 to 8 mm across | 0.3 to 0.35 mm | Not printed yet |

Don't put a hole across the join between two halves. If the halves don't close all the way, the hole gets wider.

Give the bottom edge of a flat mat a small step or bevel, because the first layer spreads.

### Sign that slides down over two rails

Not printed yet. The rails are wider at the front, so the sign can't pull off forward.

| | Gap on each side |
|---|---|
| Frame over the rails | 0.35 mm. The first try was 0.2, and I loosened it before printing |
| Letter piece inside the frame | 0.35 mm around the block, 0.4 mm around each letter |
| Letter piece over the rails | 0.5 mm, so it can sit a little off center and still clear them |

### Peg that stands in a floor and holds plates

It's on the same big gym floor, and it's part of the right half, so it prints standing up. My first floor had a post like that, and it was super strong. This one isn't printed yet.

| | Size |
|---|---|
| Peg | 8.2 mm across at the bottom, about 7.8 mm at the top, and 25 mm tall. The first floor's post was the same, but 21 mm tall |
| Flare at the bottom | 0.6 mm out and 0.6 mm tall. It fits inside the bevel under a plate's hole, so the plate still sits flat |
| Room in a plate's 9.2 mm hole | 0.5 mm on each side at the bottom, 0.7 mm at the top. It was 0.25 mm at the bottom with the old 8.7 mm hole, and the 45s were super tight |

On paper a 67 N push on the side breaks a standing peg at about 0.5 times that at 21 mm tall, and about 0.4 at 25 mm. Thick walls and holes underneath barely helped, because the layers just pull apart.

**The real post did better than my math.** So I went by the print and made the peg part of the floor. For a while it was a loose peg that printed lying down and dropped into a hole. That's stronger on paper, about 1.0 times the push at 25 mm, but it was one more small part to print and lose. If the one-piece peg ever snaps, go back to that. Print it at the strongest setting.

It holds six spares, two each of the 35s, 10s and 5s. They stack 23 mm high.

### Rack foot that pushes into a platform

It's on both floors of the [squat rack](../toys/my-gym/squat-rack-lifting-platform/), with no glue. One wide foot replaced the two square ones. I printed a short piece of the foot and tried it in three slots. The full rack isn't printed yet.

| Slot, front to back, for a 12 mm foot | Result |
|---|---|
| 12.5 mm | Looser |
| 12.4 mm | My first guess, not as good |
| 12.3 mm | The winner, on both floors now |

The slot is 6.5 mm deep. The foot is 39.4 mm wide with 4 ridges on the front, each 0.4 mm tall, so they squash about 0.1 mm.

### Hand that turns to lock on a bar

This one worked on my first Girl Lifter. The bar goes in thin side first, and a quarter turn locks it. The new girl has a [hand that snaps onto a round bar](#hand-that-snaps-onto-a-round-bar) instead, so her bar has no flat spots.

| | Size |
|---|---|
| Bar, the thin way | 7.83 mm |
| Bar, the thick way | 10 mm |
| Opening in the hand | 8.0 mm, easy to get on. 7.7 mm worked but was pretty tight |
| Hole the bar sits in | 10.44 mm |
| Fingers | 5 mm thick |

### Hand that snaps onto a round bar

It's on the [Girl Lifter](../toys/my-gym/girl-lifter/). The bar pushes straight into the front of the hand, at any angle, and still turns. I printed one hand and a bar in three sizes.

| Bar | Result |
|---|---|
| 9.88 mm | The winner. A bit tight, which should help it last |
| 10.0 mm | Not picked |
| 10.12 mm | Not picked |

### Hand that clicks onto a bar

Two springy fingers go around a 10 mm bar that has a flat side. The flat side sits against the palm. Turned the other way, the bar sits too far out and the fingers can't get around it.

| | First try, too loose, no click | Now, not printed yet |
|---|---|---|
| Room around the bar, on each side | 0.2 mm | 0.05 mm tighter than the bar, so the fingers press on it |
| How far each fingertip reaches past the widest part | 0.15 mm | 0.55 mm. The test piece also has 0.4 and 0.7 |
| Fingers | 1.8 mm thick | 1.4 mm thick |
| Slit beside each finger | 3.4 mm deep | 5 mm deep |

On paper the plastic stretches about 1.4% at the middle size, 1.1% at the lightest and 1.7% at the strongest. About 1.5% is the limit for clicking it in again and again, so pick the lightest one that holds.

### Arms on a little figure

The new joints are on the [Girl Lifter](../toys/my-gym/girl-lifter/). They're bigger than the first ones and meant to stay put. The whole story is in [My Gym lifters](my-gym-lifters.md).

| Joint | How it works | Fit test |
|---|---|---|
| Shoulder pin | 36 mm long with two springy legs at each end. A nub on each leg clicks into eight dips in the arm, so it stops every 45 degrees | Both sizes fit well. Nubs that reach 5.98 mm from the middle were a bit snugger than 6.22, so that's the size now. On the real girl it was quite hard to get in. I had to start at a bit of an angle and wiggle, with force. It's super durable once it's in, so I'm keeping it |
| Elbow | The ring only goes on when the arm is bent to 105 degrees. Then it turns and it's locked on, with a click every 30 degrees | The middle post was just right. 0.16 mm thinner or fatter across didn't work as well |

These are the numbers from the first girl. She worked, but I had to push an arm back in sometimes.


| Shoulder | First try, wouldn't go on | Works |
|---|---|---|
| Pin | 4.65 mm across, with a flat side, held with glue | 5.2 mm across and round, with a groove near each end. It goes in a 5.7 mm hole. The test also had 4.8 and 5.0 |
| Length of the pin | 34.4 mm | 36.6 mm. It stops about 0.25 mm from the end of the hole in each arm. 32.7 mm was too short, see below |
| What holds the arm on | Glue | A springy tongue in the arm that drops into the groove in the pin |
| What holds the pose | Nothing. The curved stop, 1.7 mm wide in a 2.3 mm groove, only kept the arm from turning too far | The ridge on her shoulder sits in a ring in the arm. The ring has deeper spots, and the arm lifts 0.4 mm to turn from one to the next |

| Elbow | Too loose | Works |
|---|---|---|
| Room around the 7 mm post, on each side | 0.28 mm | 0.13 mm |
| Click | 0.38 mm | 0.52 mm |

**Give a pin something to stop against.** My first new pin was 2.2 mm short of the end of its hole. Pushing on the second arm likely shoved the pin deeper into the first one, so there was nothing left for the second arm to grab.

**Arms sit wider than they're drawn.** Her hands were meant to be 40 mm apart, outside edge to outside edge. About half of one hand didn't fit in 41 mm.

### Foot that clips onto a brick, and a head that pops off

The second test for the [clip-on space hero](../toys/brick-figurines/clip-on-space-hero/) has a winner, 5 dots for both. Every size on the first one was too tight. A brick's studs are 4.8 mm across, about 1.8 mm tall and 8 mm apart.

| | Size |
|---|---|
| Hole for a stud | Square and 2.4 mm deep. 4.9, 5.0 and 5.1 mm wide were all too tight. **5.6 mm fits real bricks well.** That test went from 5.2 to 5.7 |
| Neck post | 6.4 mm across, round |
| Hole for the neck | Square with round corners. 6.5, 6.6 and 6.7 mm wide were all too tight. **7.2 mm fits the post.** That test went from 6.8 to 7.3 |
| Flare at the bottom of each hole | 0.3 mm on each side, 0.4 mm tall |
| Foot | Up to 5.2 mm in front of the middle of the stud, so it clears the next row |

The space hero's file still has 5.0 mm feet and a 6.6 mm neck hole, so he needs the new sizes before anyone prints him. At 5.6 mm, the wall between each foot hole and the gap between his legs gets thin, so close that gap at the bottom.

The holes likely print smaller than they're drawn, because even 0.3 mm of room was too tight. I made them square so a round post would only touch in four spots, with less to jam on than a round hole.

The neck is fatter than a stud on purpose, so only his own head fits on it.

### Printed brick with studs

Not printed yet. It's the brick that goes with the clip-on space hero.

| | Size |
|---|---|
| Brick | 31.8 x 15.8 mm and 9.6 mm tall, two studs by four, with studs 8 mm apart |
| Studs | 4.8 mm across and 1.8 mm tall. The test has 5.0 down to 4.5, in steps of 0.1, for 1 to 6 dots |
| Holes in the bottom corners | 5.6 mm square and 2.4 mm deep, the same as the clip that fits. These do the gripping |
| Holes in the bottom middle | 5.9 mm, no flare. They only make room for studs, so the brick isn't too hard to pull off |
| Thinnest wall at the bottom | 0.8 mm. The clip that printed fine had 0.7 |

4.8 is my best guess because the neck and the feet both fit with 0.8 mm of room. One was on a post I printed and the other was on a real stud. So a printed post likely comes out close to the size it's drawn, and it's the holes that shrink.

### Weight plate that slides on a bar

They're from the [mini barbell](../toys/my-gym/mini-barbell-weight-plates/). A plate should slide on with no push, and the [star clip](#springy-clip-on-a-bar) does all the holding. The 45s were super tight, on the bar and on the [floor's peg](#peg-that-stands-in-a-floor-and-holds-plates), so every plate has a bigger hole now. The racks, the push sled and the gym floor use the same bar or plates, so they need the same numbers. The gorilla uses the same plates with my old flat bar, because a round one could roll out of its hands.

| Hole in the plate | Room on each side of the 8 mm bar | Result |
|---|---|---|
| 8.7 mm | 0.35 mm | Super tight on the 45s |
| 8.9 mm, likely the 35s I tried | 0.45 mm | Better |
| 9.2 mm, on every plate now | 0.6 mm | Not printed yet |

The end of the bar is 8 mm across and round, and the middle is 10 mm. The hole has a 0.6 mm bevel at both ends. Change the plates before the bar or the peg, because they're the quick part to print.

### Springy clip on a bar

It's a split ring with five small pads, so only the pads touch the 8 mm bar. I printed all four. The third was really good, but I wanted it just a bit tighter, and the fourth is the official one now.

| | First try | A little tighter | Almost | The winner |
|---|---|---|---|---|
| Gap between the pads | 7.85 mm | 7.55 mm | 7.4 mm | 7.25 mm |
| Ring | 1.4 mm thick | 1.6 mm | 1.6 mm | 1.6 mm |
| Pads | 1.6 mm tall | The same | The same | The same |
| Split | 3 mm | The same | The same | The same |
| How it fit | Fell off easily | Worked well | Really good, but I wanted it a bit tighter | The keeper |
| Hold, on paper | About 1 N | About 4 N | About 6 N | About 7.5 N |
| How much the plastic bends, on paper. The limit is 1.5% | 0.2% | 0.6% | 0.8% | 1.0% |

### Lid that twists and locks

Not printed yet. It's on the [kettlebell box](../toys/kettlebell-treasure-box/), because you pick that one up by its lid. Two tabs on the box's ring slide under two tabs in the lid.

| | Size |
|---|---|
| Ring on the box | 47 mm across, 2 mm thick, 7.2 mm tall |
| Tabs | 2, each sticks out 2.5 mm, sloped 45 degrees underneath so they need no supports |
| Room around the ring and tabs | 0.4 mm on each side. The test rings also have 0.5 and 0.3 |
| Turn from open to locked | 72 degrees |
| Bump that stops it turning back | 0.9 mm. The lid rises about 1.2 mm when it's picked up, and the tabs settle behind it |

It has one wide hole and no ridges, so it fits the same at every turn.

### Drawer with a springy click

Not printed yet. It's on the [plyo box](../toys/my-gym/plyo-box-with-secret-drawer/).

| | Size |
|---|---|
| Sliding room | 0.35 mm on each side, from the sliding lid. The test also has 0.45 and 0.25 |
| Click bump | 0.65 mm tall, on a springy tab on each side |
| Tab | 1.8 mm thick, 8.8 mm wide, about 20 mm long |

On paper it takes about 5 N to push out, and the tab stretches 0.6% at most. Keep a solid rail over the tabs, or the end of the drawer pulls off.

### Tongue with springy ends

Not printed yet. The [squat rack](../toys/my-gym/mini-squat-rack-pull-up-bar/) and the [push sled](../toys/my-gym/mini-gym-push-sled/) both use it, with the same test piece. If this number changes, change both.

| | Size |
|---|---|
| Tongue | 10 mm thick, goes 8 mm deep |
| Slot | 0.25 mm of room at each end, 0.2 mm front and back |
| Bump at each end | 0.42 mm, so it presses in about 0.17 mm |
| Springy ends | 2.4 mm thick, behind a 1.5 mm slit that is 16.5 mm tall |
| Slots on the test | 0.12 mm looser and 0.12 mm tighter on each side |

On paper it takes about 13 N to push in and stretches 0.5%, or 0.7% if the printer runs tight. That's 2 to 3 times what the push needs. If the printer runs loose, it only holds lightly.

### Seat that slides on a rail, and a T that drops in

Not printed yet. Both are on the [rowing machine](../toys/my-gym/otter-rowing-machine/), with 0.35 mm on each side from the sliding lid. The test has 0.45 and 0.25 too. The T has no click. A small ramp carries the rail when you lift the front half.

### Strings that something climbs

Not printed yet. It's on the [sloth](../toys/rope-climbing-sloth/).

| | Size |
|---|---|
| Hole in each hand | 3.4 mm, 17 mm long, leaning in 42 degrees toward the top |
| Hole a double knot can't pull through | 3 mm |
| String | Fuzzy cotton, about 2 mm thick, 10 inches and no longer |

The lean is what makes it climb. Straight holes just slip, and so does smooth string.

### Springy tail that flicks

These are from the [jumping cat](../toys/jumping-cat/). You press the end of the tail down to the table and let your finger slip off.

| | First try, broke coming off the printer | Now, not printed yet |
|---|---|---|
| Body | 1.2 mm thick, with a 1 mm rib under each side | 2.4 mm thick, no ribs |
| Tail | 1.2 mm thick, about 19 mm from the body to where you press | 2 mm thick, about 30 mm |
| Tail width | 6.6 mm at the body, 5 mm at its narrowest | 10.8 mm at the body, 6 mm at its narrowest |
| Tip | 2 mm thick and 7 mm wide | 4.4 mm thick and 9.2 mm wide. The extra weight helps it jump |
| How far the tip can go down | 3.4 mm | 3.6 mm, then the table stops it |
| Gap beside the tail | 1.2 mm | 1.6 mm, with round ends so it doesn't crack there |
| Legs | 4.4 mm across | 5.4 mm, and wider at the body |
| Back feet | 0.7 mm past the tip of the tail | The same. Any less and a push tips the toy over |

On paper, with the same math for both:

| | First try | Now |
|---|---|---|
| Push to press the tail down | 3.3 N | 6.6 N |
| Push that would break the tail | About 4 N | About 12 N |
| How much the plastic bends | 1.45% | 1.0% |
| Jump | About 5 cm | About 3 cm |

The first tail had almost nothing to spare. **Aim for a tail that breaks at about twice the push it needs, or more.** Print it flat, so the layers run along the tail. A thicker tail bends less before it cracks, so if you make it thicker, make it longer too. Keep the legs inside the body's outline, or they block the tail.

### Branch and floor that click on

Both are on the [tree house](../toys/tree-house-with-swing/), and it turned out fantastic. Start here for the next click like this.

| | Size |
|---|---|
| Springy legs on the branch | 1.7 mm thick, behind a 1.5 mm slit |
| Catch on each leg | 0.6 mm |
| Square peg the house clicks onto | 24 mm wide, with 0.55 mm springy bumps in the house's floor |
| Room for the swing's rings going over the branch | About 0.5 mm all around |

On paper the branch takes about 22 N to push in.

### Round bar in two halves with a springy key

Not printed yet. It's on the [barbell to-do list](../toys/barbell-to-do-list-fidget-toy/). A round bar can't print lying down by itself, and one printed standing up snaps easily. So each half prints on its flat side, and the flats hide inside. A [snap-off stand](#snap-off-stand-under-a-round-bar) is the other way to do it.

| | Size |
|---|---|
| Bar | 73.5 mm long, 13 mm in the middle with a 15 mm thumb band, 8 mm at the ends |
| Slot in each half | 25.4 x 3 mm and 2.6 mm deep, only in the fat part. 0.4 mm wider on each side at the bed |
| Key | A curved strip 25.1 mm long, 2.4 mm thick and 4.4 mm tall |
| How far the curve presses in | 0.3 mm. The other two keys are 0.15 and 0.45 |
| Bevel along the seam | 0.3 mm, so a spread first layer shouldn't leave a lip |
| Hidden slits in each half | 0.3 mm wide. They're meant to make the slicer add walls, so a light print comes out almost solid |

On paper, with no glue and a light print, it takes 1.4 times 67 N bent over two thumbs and 1.5 times on its very end. If the slicer skips the slits, it's only about 0.9. Super glue should about double it.

### Round bar in an open cradle, and plates in slots

Not printed yet. It's on the same toy's rack.

| | Size |
|---|---|
| Cradle | 13.9 mm wide for the 13 mm bar, so 0.45 mm on each side. The test also has 14.2 and 13.6 |
| Posts | As close to the plates as they'll go, so the bar shouldn't tip out when only one end is loaded |
| Slot a plate stands in | 0.9 mm wider than the plate, with a round bottom. The test also has 1.2 and 0.6 |

### Drum that turns and clicks

Not printed yet. It's on the [note-eating monster](../toys/note-eating-monster-fidget-toy/).

| | Size |
|---|---|
| Neck of the drum | 17 mm in a 17.7 mm notch, so 0.35 mm on each side. The test also has 0.45 and 0.25 |
| Room around the drum | 0.8 mm |
| Slot in the drum | 4 mm at the mouth and 3.4 mm at the back. Never 5 mm or more, to keep fingertips out |
| Click spring | A strip 30.2 mm long, 3.4 mm wide and 1.0 mm thick. The soft one is 0.8 and the firm one is 1.2 |
| What it clicks on | A six-sided end, 11.4 mm across, with 2 mm round corners |

On paper the spring stretches 0.9% at the middle size, 0.7% on the soft one and 1.1% on the firm one.

### Pins that hold a head on for good

Not printed yet. They're on the same monster, four of them.

| | Size |
|---|---|
| Pin | 6.6 x 3.6 mm, with a springy end each way |
| Socket | 6.9 x 3.95 mm, so 0.15 to 0.18 mm on each side |
| Springy legs | 1.4 mm thick |
| Catches | 0.65 mm. The looser pin has 0.55 and the tighter one has 0.75 |

On paper each pin takes about 9 N to push in, and the legs stretch 1.3%. It goes in once and stays.

### Snap-off stand under a round bar

I've printed two, and both bars came out great. The first stand was hard to pull off, and I needed scissors a couple of times. The second was lighter and had a tab to pull, and I couldn't get it off at all. There's a third one now, and it isn't printed yet. It's under the bar of the [mini barbell](../toys/my-gym/mini-barbell-weight-plates/), so the bar can print lying down with Support set to None.

| | Second try, stuck for good | Now, not printed yet |
|---|---|---|
| Foot | 9 mm wide and 0.6 mm thick, as long as the bar | The same width, 0.8 mm thick so it shouldn't tear while it peels |
| Ribs | 29, each 0.8 mm thick, about 3 mm apart | 18, each 0.8 mm thick, 4 to 5 mm apart |
| Room between a rib and the bar | 0.2 mm, one layer | 0.4 mm, two layers |
| Teeth that hold the bar | 7 spots, each tooth 0.6 x 0.8 mm where it meets the bar | 3 on every rib, each 0.5 x 0.7 mm. The test also has 2 teeth, and one long 3.3 mm tooth |
| Height under the middle of the bar | 3.3 mm | 4.3 mm, so there's more room to bend it |

Slicing both on paper, in 0.2 mm layers:

| | Second try | Now |
|---|---|---|
| Stand that touches the bar | 12 mm² | 19 mm² |
| Stand just one layer below the bar, where it can stick | 130 mm² | None |
| Most at any one rib | 9.6 mm² | About 1 mm² |

**One layer is not a gap.** Plastic printed over it sags and sticks. Leave two layers, and let small teeth do all the holding.

The bar's underside has to cross from rib to rib, so keep the ribs under 5 mm apart. The teeth are under the hands and plates now too, so sand that line smooth. If a bar is too long for the bed, lay it on a slant.

### Bars that snap off

Bars of 1.2 x 1.0 mm between parts printed solid and had to be cut. The new ones are 0.8 x 0.6 mm and narrow to 0.45 x 0.4 mm right where they meet the part. They worked way better, so every wall and roof pack in the [house kit](../toys/clip-and-build-house-fort-kit/) uses them now.

- Tiles are 4 mm apart, with 6 bars in each gap.
- Land each bar on solid wall, away from holes and from the middle of an edge, where the clip goes.
- Turn each tile so its holes print well standing up. A heart goes upside down, so its point is the ceiling. Raised lines run up and down.

The window, heart window and roof 4-packs aren't printed yet. The window panes break my 5 mm ceiling rule. Each one has a flat top 12.5 mm across, held at both ends, so check that one for drooping.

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
- **Thicken anything that sticks out.** Horns, ears, fins, wings and gills should be thick at the base with blunt ends. The baby dragon's wings went from 4.2 to 5.6 mm. The winged cat's went from 5 to 6.8 mm, with ribs about 8 mm thick, and it isn't printed yet.
- **Remember that layers split.** A tall thin piece breaks across its layers, so it's weakest when it's pushed sideways.
- **Assume small parts.** Anything that fits through a toilet paper tube is a choking hazard. Every listing says "Not for children under 3".
- **Think about how a kid will use it.** The false floor pops up when it's pushed, so the steps say to use the eraser end and keep your face clear.
- **Charms are for hanging up,** not for wearing on a cord around a neck.
- **Don't suggest filling a box** with button batteries, small magnets or loose candy mixed with plastic gems.
- **Tug every piece that sticks out** on the finished print.
- **Pull harder on paper than a kid would.** The US test for toys for ages 3 to 8 pulls with 15 pounds (67 N). I check arms, posts and fingers at that, at a strong setting and a light one.
- **Look for anything a kid could fall on.** No bare poles or tall posts. Join two poles into one rounded handle, and keep posts short and round on top.
- **Look for a gap that closes.** If part of a toy turns or slides past an edge, a finger can get caught. A gap a child can reach should start under 5 mm, or never close below 12 mm. Check it all the way around, with every lid and base off too.
- **Bend it in your hands on paper.** Check a bar over two thumbs, not just a push on the end.
- **Strings are 10 inches or shorter, with no loops.** Don't leave a hole that asks for a string.
- **Poke it on paper.** A toy that stands up should stay up with a light poke from the front, the back and the side.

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
| Dec 30, 2026 | Clip-on space hero | The looser fit test worked. 5 dots won for the feet and the neck, 5.6 and 7.2 mm | Both have 0.8 mm of room in all, much more than I first guessed. Likely the holes shrink and the posts don't | Start a small square hole over a round post at 0.8 mm bigger than the post, and test around it |
| Dec 30, 2026 | Ski pen holder | The points of the sun on the rim were a little weak. Caught before printing | They stand up from a wall that was only 2.4 mm thick, so a push on one bends the whole top edge | A 3.8 mm wall. If a rim has shapes standing on it, check a push on the tallest one, not just the figures |
| Dec 29, 2026 | Mini barbell | The 45 plates were super tight on the bar and on the floor's peg. The 35s were better | Likely the holes print smaller than they're drawn, like the brick feet did. The 45s had 8.7 mm holes, and an older 35 file had 8.9 | 9.2 mm holes in every plate. A part that should slide on by itself needs about 0.5 mm or more on each side, and the clip does the holding |
| Dec 29, 2026 | Mini barbell | The new bar looks fantastic, but I couldn't get its stand off at all | Likely the ribs. There were 29 of them, up to 6.8 mm wide, and they followed the bar's curve just one layer away. The bar's plastic likely sagged onto them and stuck. I'd made the stand lighter, but I never printed a small piece to see if it peeled | Keep ribs two layers away and let only small teeth touch. Slice it on paper and add up everything within one layer of the part, not just what touches. There's a peel test now |
| Dec 29, 2026 | My Gym lifter | The shoulders on the girl were quite hard to get in, but super durable once they were | Likely the nubs on the pin. The test told me the size fit, but not how hard it is to push on when the pin is already in her body | Keep the size, because it stays put. Say in the steps that it takes force, and to start at a bit of an angle and wiggle |
| Dec 29, 2026 | My Gym floor | The loose peg for spare plates was an extra part I didn't need. Changed before printing the floor | I went by my math, even after the one-piece post on my first floor was super strong | Build the peg into the floor, with a small flare at the bottom. Split a part only when a real print shows it has to be |
| Dec 29, 2026 | House kit | The clips are really hard to push on, especially on the roof pieces | Likely three things. The flat tiles are 2.8 mm and the slot is 2.5, half the ridges sit deep in the slot where the arms can't bend, and the peak clip is solid underneath. I also picked the fit by how well it held, not by how hard it was to push on | Let a kid try the fit test. Grip near the mouth, leave room behind it, and make sure both arms can bend. The new test has all three clips in four sizes |
| Dec 28, 2026 | My Gym floor | The peg only held three spare plates, and I have six. Caught before printing the right half | I made it short because of my math, and never counted the plates. The taller post on my first floor was super strong | Count everything a holder has to hold before picking its size. When a real print holds up better than the math, go by the print |
| Dec 28, 2026 | My Gym floor | The middle pocket on the fit test, 0.3 mm of room on each side, fit the new tabs best | Likely the springy sides. The old solid tabs had 0.2 mm and needed a hammer | Start at 0.3 mm for a tab with springy sides. The small test picked the size before two long prints |
| Dec 28, 2026 | Clip-on space hero | All three sizes on the fit test were too tight, for the feet and the neck | Likely the holes print smaller than they're drawn. My sizes were also too close together, with only 0.1 to 0.3 mm of room | For a joint I've never printed, test a wide range of sizes, so one is sure to be too loose. The new test has six, with 0.4 to 0.9 mm of room |
| Dec 28, 2026 | Space hero | He was about twice the size of a brick figure, and his flat base couldn't clip onto a brick | I never checked his size or his feet against a real brick | Pick the size from what it has to fit, before drawing it. There's a small one now that clips on |
| Dec 28, 2026 | Clip-on space hero | A stud-size neck could have snapped with a sideways yank. Caught before printing | 4.8 mm is thin, and the layers run across it | 6.4 mm neck, which takes less than half the strain on paper |
| Dec 28, 2026 | Space hero | His raised arm could have snapped with a hard pull. Caught before printing | It was about 9 mm thick at the hand and chest, and the long blaster gave a pull more leverage | About 11 mm thick, a shorter blaster, and the arm joined right into the chest. On paper it holds 67 N with about 1.8 times to spare |
| Dec 28, 2026 | My Gym lifter | The new shoulder, elbow and hand all fit on the first test plate. The thinnest bar and the middle elbow won, and both pin sizes worked | Likely the bigger joints. They didn't have to fit a body I'd already printed | Use these sizes for every lifter, and give the Boy Lifter the same arms |
| Dec 27, 2026 | House kit | The heart window and door came out thinner than the plain walls, and all of them were 2.5 mm in the file | Likely the direction they print. Those two print flat, and 2.5 mm isn't a whole number of 0.2 mm layers. The plain walls print standing up | Flat tiles are 2.8 mm now. Use whole layers for anything flat, and compare a flat part to a standing one before printing a lot of them |
| Dec 27, 2026 | House kit | The thin bars between the walls worked way better than the first ones | They narrow right where they meet the wall | Use thin bars in every pack |
| Dec 27, 2026 | My Gym lifter | It works! She holds a full bar over her head. I sometimes have to push an arm back in at the shoulder or elbow | Likely the springy parts are small. They had to fit the hole in the body I'd already printed | Leave room for bigger joints before printing a body |
| Dec 27, 2026 | Mini barbell | The bar came out great, but its stand was hard to pull off. I needed scissors a couple of times | Not sure yet. Likely the ribs stuck to the bar in spots, or the little teeth are still too thick | Try a stand on a small piece before the whole bar, and check that it peels off by hand |
| Dec 26, 2026 | Mini barbell | The flat side looked odd and made the bar hard to get into a hand | It ran the whole length, so the bar could print lying down | Print a round bar on a snap-off stand, with flats only where the hands go |
| Dec 26, 2026 | My Gym lifter | One arm went on great, and the second wouldn't stick at all | Likely the pin. Nothing stopped it from sliding too deep into the first arm | Make the pin reach almost to the end of its hole on both sides |
| Dec 26, 2026 | My Gym lifter | The best shoulder, elbow, pin and hand were all different sizes on the test | Each joint is its own kind of fit | Put every joint on one test plate in 3 sizes, and pick each one by itself |
| Dec 27, 2026 | My Gym squat rack | The tightest slot on the fit test, 12.3 mm, held the rack's foot best | My guess in the middle, 12.4 mm, likely left the ridges with nothing to press on | Let the ridges press in about 0.1 mm. The small test saved me from printing the wrong floor |
| Dec 27, 2026 | My Gym floor | The small one-piece platform felt too small after I'd had the big floor | I shrank the floor to get rid of a bad joint | Fix the joint and keep the size. Now there are two floors to pick from |
| Dec 27, 2026 | My Gym floor | The post for spare plates could have snapped off with a hard push. Caught on paper, after I'd printed the first floor | It was a thin post printed standing up, on top of loose infill | I made it a loose peg that printed lying down. It's part of the floor again now, because the real post held up |
| Dec 27, 2026 | Mini barbell | My lifter's hands didn't fit between the shoulders of the bar | They were 41 mm apart, and I never checked the hands against them | A round bar with 50 mm of room. Check hands against the bar before printing |
| Dec 26, 2026 | Tree house | The click test took 45 minutes, a long time for a test | It was a big chunk of the tree and the floor | Test only the hole. If the part you'd change is the quick one, skip the test and use the real parts |
| Dec 26, 2026 | Great white shark | The two front bottom teeth could have snapped off. Caught before printing | They were about 3 mm tall with little gum behind them. My first test pushed on a different tooth, and that one held | A taller gum behind them. Test every different tooth, not just one |
| Dec 26, 2026 | Great white shark | He tipped over too easily. Caught before printing | His big head leans out past his body, and he only stood on his belly and tail | A flat puddle about 3 mm tall under him. On paper he can lean about 38 degrees before he goes over. It was 19 |
| Dec 26, 2026 | Note-eating monster | His mouth could have pinched a child's fingertip hard. Caught before printing | It was an open pocket, 13 mm wide, that turned past his lip and closed to about 1.5 mm. I'd only checked if parts would break | A slot 4 mm high, with rounded lips. Check every moving gap with a 5 mm rod, all the way around |
| Dec 26, 2026 | Barbell to-do list | The round bar could have snapped in the middle when bent over two thumbs. Caught before printing | Two halves with no glue bend one at a time, and the slot for the key was right there. I'd only checked a push on the end | A fat middle, 13 mm where it was 10. Check a bar by bending it in the middle too |
| Dec 26, 2026 | Barbell to-do list | The ends of the bar were too weak. Caught before printing | The slot for the key ran all the way through them. Stopping it short didn't help by itself, because a light print fills the ends with loose infill | Keep the slot in the fat part, and add thin hidden slits so the slicer lays more walls. I haven't checked that my app does that |
| Dec 26, 2026 | My Gym squat rack | A thin brace under each hook ended in a sharp point. Caught before printing | I'd only checked if the rack would break, not if it was sharp | Slice every tip on paper, half a millimeter and a millimeter back, and round off anything thin |
| Dec 26, 2026 | My Gym monster | A hard push on a horn could still break it in a light print. Caught before printing | Likely the thin skin near the tip, because a wider root didn't help much | Short fat horns, and say to use the strongest setting |
| Dec 26, 2026 | Star clips | They seemed great at first, but they aren't tight enough and fall off easily | Likely the gap. It was only 0.15 mm smaller than the bar, and a bar that prints a little thin uses that up | Make the gap 0.6 mm smaller than the bar, with a slightly thicker ring. I printed it and it fits really well. I wanted it just a bit tighter, so it's 0.75 mm smaller now, and that one's the keeper |
| Dec 26, 2026 | My Gym lifter | The arms wouldn't go onto the one-piece body | Likely the first layer closed the pin hole and the groove, which both opened on the bed. The steps also didn't make it clear that a pin holds the arms on | Start openings wider on the bed, print a small shoulder test first, and don't count on glue. See [My Gym lifters](my-gym-lifters.md) |
| Dec 25, 2026 | My Gym lifter and dog | Figures glued together from small pieces were a mess. The heads fell right off | The neck joint didn't fit tightly, and there were too many tiny pieces for this printer | Print each figure in one piece. It came out way better |
| Dec 28, 2026 | Finger scooter | The two axles on the rail were way too tight to go into the deck. The middle legs fit fine | Likely the flat tops of the holes sagged and the first layer of the axles spread, with only 0.25 to 0.35 mm of room | Leave about 0.45 mm or more around a long pin in a sideways hole, and point its tip. Change the rail, not the deck, because it's the quick one to print |
| Dec 26, 2026 | Finger scooter | I had to start a new print for every wheel and axle | Each small part was its own file | One plate with all the small parts and the test piece. It isn't printed yet |
| Dec 26, 2026 | Finger scooter | A pencil poked into an axle hole could have snapped the rail that holds the wheels. Caught before printing | The holes went all the way through, and the axle tips were right there to push on | Close the far end of an axle hole, and leave no gap a fingernail fits in |
| Dec 25, 2026 | Finger scooter | The wheels didn't turn well, and it was almost as big as the half pipe | Likely the axles, 6 mm in a 14 mm wheel. The sides of the wheels likely rubbed too, with only 0.4 mm of room and a spread first layer. I also never checked its size next to the ramp | Thin axles, let only the middle of a wheel touch, and flare what starts on the bed. Print one wheel in a test piece first. Look at a new part next to what it goes with |
| Dec 25, 2026 | Tree house | The branch that holds the swing could have snapped with a hard pull. Caught before printing | I'd only checked it at a strong setting, and the STL doesn't carry the setting | Check 67 N at 2 walls and 15% infill. Thin slots inside a part make the printer lay solid plastic there |
| Dec 25, 2026 | Tree house | The swing's rings would likely have jammed going on. Caught before printing | Only about 0.1 mm of room over the end of the branch | About 0.5 mm all around |
| Dec 25, 2026 | Mini kittens | The ears came out weak on paper. Caught before printing | Too thin at the bottom, and the layers run across them | About 4 mm thick at the bottom, even on a toy this small |
| Dec 25, 2026 | Mini kittens | The eyes looked googly. Caught before printing | They had rings and notches, too much detail for a face this small | Big smooth domes. Dot them with a marker for color |
| Dec 25, 2026 | Finger scooter | The neck could have snapped with a push sideways, and left a sharp stub. Caught before printing | It stood on a strip 8 mm wide between the wheels, and the layers run across it. I'd only checked a push from behind, at a strong setting | Check 67 N sideways, forward and back, at a light setting too. The neck is as wide as the deck now |
| Dec 25, 2026 | Finger scooter | A push from the side could have knocked a wheel out. Caught before printing | Each wheel sat on two short pins between springy arms | Give each wheel an axle that goes all the way through solid sides |
| Dec 25, 2026 | Half pipe | A snugger puzzle edge went together, but it still didn't hold | The hooks were only 3 mm thick and came out sunken or missing. They also only caught in one direction. I was fixing the gap when the shape was the problem | Check that a joint holds in every direction before changing its gap. Run the hook the whole width, with no little posts |
| Dec 25, 2026 | Half pipe | The puzzle edge fits, but it's loose | I borrowed 0.35 mm on each side from the sliding lid, and a lid is supposed to slide | Somewhere between 0.2 and 0.35 for a puzzle edge. A gap that slides well is too big for a joint that should stay put |
| Dec 25, 2026 | Cat with wings and horns | It tipped over backward with a tiny poke. Caught before printing | Not enough of the cat touched the table behind it | The tail wraps farther back and sits flat, like a kickstand. Check a poke from every side |
| Dec 25, 2026 | Cat with wings and horns | The wings had little strength to spare if the cat was dropped. Caught before printing | They were 5 mm thick, and the layers run across them | About 2 mm thicker from front to back, which takes off about a quarter of the strain on paper and hardly shows from the front |
| Dec 25, 2026 | Hand that holds a bar | The bar was loose, with no click, and the fingers didn't look curved | Likely the catch, only 0.15 mm on each side with 0.2 mm of room around the bar. The bar also looked turned the wrong way in the photo | Make the catch bigger than the wiggle. Curl the fingers past the middle of the bar, and say which way the bar goes |
| Dec 25, 2026 | Rack that stands in the display floor | The feet were way too loose in their holes | Likely two things. I went from 0.2 to 0.4 mm on each side because the floor tabs had stuck, and a puzzle tab isn't the same kind of joint. One hole also sits across the join, and the halves don't close all the way | Change one kind of joint at a time and print the test piece first. Keep holes away from a join |
| Dec 25, 2026 | Display floor in two halves | The halves wouldn't go together, after two long prints | Likely the gap, only 0.2 mm on each side. The print list also didn't say that one half drops down over the other | Print a small tab and pocket before a big flat part. Put how it goes together on the print list |
| Dec 24, 2026 | Push sled | Two tall poles stood right under where a kid's face would be. Caught before printing | I copied the real sled | Join them into one rounded handle. It's about 4 times stronger too |
| Dec 24, 2026 | Squat rack | The arms and posts could have snapped if someone leaned on them. Caught before printing | It prints on its back, so the layers run across the arms, and holes through the posts made them weak | Shorter, deeper arms, thicker posts, and dimples in place of holes |
| Dec 24, 2026 | Push sled, squat rack | The first springy feet were far too stiff, and the next ones would have cracked. Caught before printing | One had nothing that could bend, and the other had two thin prongs | One wide tongue with a slit behind each end |
| Dec 24, 2026 | Kettlebell box | Picking it up by the handle would likely have dropped the bottom. Caught before printing | The lid only pushed on, and the handle is part of the lid | If the lid is the handle, it has to lock |
| Dec 24, 2026 | Kettlebell box | The handle was too thin. Caught before printing | 10 mm wasn't enough at a light setting | 13 mm, with thick rounded legs |
| Dec 24, 2026 | Plyo box | The drawer's end could have pulled right off. Caught before printing | The slots for the springy tabs cut through its top edge | A solid rail over the tabs |
| Dec 24, 2026 | Rowing machine | A click between the two halves would have taken a huge push. Caught before printing | Nothing in the joint could bend | No click. It drops in, and a ramp carries it |
| Dec 24, 2026 | Gorilla | The fingers were too easy to break. Caught before printing | Sharp inside corners, and 6 mm at the root | Round corners and about 8 mm |
| Dec 24, 2026 | Sloth | It slid down when it should have climbed. Caught before printing | The string holes went straight through the hands | Lean the holes in toward the top |
| Dec 24, 2026 | Jumping cat | It broke just coming off the printer | Likely too thin. The body and tail were 1.2 mm, only 6 layers, and I'd thinned them to save time | Work out what breaks it before making a part thinner. The body is 2.4 mm now |
| Dec 24, 2026 | Sleeping cat | The lid was much too tight and wouldn't go all the way on | Likely the ridges. The lid is round, so the ridges on the ring and in the lid only miss each other at some turns. The shark is an oval, so it never had this problem | Smooth ring on round boxes, with ridges only in the lid. Check the fit at every turn, not just one |
| Dec 24, 2026 | Jumping cat | The tail stuck out past the back feet, so pushing on it would have tipped the cat over. Caught before printing | A push behind the last foot lifts the front | Back feet reach past the spot you push |
| Dec 24, 2026 | Jumping cat | The first drawing was about 16 minutes on paper, and I wanted 9 or less. Caught before printing | A 1.8 mm body and four chunky feet | I thinned the body to 1.2 mm and added ribs, and that was a mistake. It broke, see above. A longer print beats a broken one |
| Dec 24, 2026 | Reindeer bowl and plate | The plate filled the bed lying flat, so the bowl wouldn't fit with it. Caught before printing | One bed is only 70 x 80 mm | Stand a flat piece on a wide, straight edge behind the other one. It printed great. The edge touches the bed about 14 mm deep, for a plate 87 mm tall |
| Dec 24, 2026 | Reindeer bowl and plate | The bowl's antlers could have snapped into small pieces. Caught before printing | 7 to 8 mm thick with 20 mm of antler above, pushed across the layers | About 10 mm at the bottom of an antler. Printed on Dec 24, and very durable |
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
