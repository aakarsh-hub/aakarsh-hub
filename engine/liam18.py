# 21 Dec: the queued videos of 22-28 Dec re-voiced with Liam, loop endings, v14 card, Nev hook shot.
# Each list is aligned to the spec's kept lines (after DROP); leading [tag] goes to the voice only.
LIAM = {
 "b3_02_keyboard": [
  "[curious] Your F and J keys have tiny bumps.",
  "[warm] Run your thumb over them right now.",
  "[mysterious] Those bumps have a job.",
  "[confident] Your two index fingers rest right on those bumps,",
  "so all eight fingers find their place without looking.",
  "That's how skilled typists hit seventy words a minute with their eyes on the screen.",
  "[amazed] Even the five on a number pad has one. Now you know why"],
 "b4_01_plane_list": [
  "[excited] Three hidden things on every plane. And number one makes no sense.",
  "[intrigued] Number three. Feel under the aisle armrest, right by the hinge.",
  "A hidden button lets it lift straight up.",
  "[intrigued] Number two. See a black triangle above a window?",
  "That seat has the best view of the wing, so the crew can check it for ice.",
  "[dramatic] Number one. Smoking is banned on planes, but the toilet door still has an ashtray.",
  "[amused] The law demands it. If someone lights up anyway, the cigarette goes there, not in the bin."],
 "b3_03_coin_ridges": [
  "[curious] Why do coins have ridges on the edge?",
  "[confident] Grip? Decoration? Neither.",
  "[mysterious] Blame a three hundred year old crime.",
  "[calm] Coins used to be made of real silver and gold,",
  "so people shaved slivers off the edges and kept the metal.",
  "It got so bad, Isaac Newton hunted the shavers down himself.",
  "[dramatic] Ridges made any shaving instantly obvious.",
  "[amazed] A US dime still has one hundred eighteen of them."],
 "b3_06_side_mirror": [
  "[confident] Your side mirror is lying to you.",
  "Read the bottom line. Objects are closer than they appear.",
  "[mysterious] That mirror is curved on purpose.",
  "[dramatic] The curve shows you more of the road,",
  "including your blind spot.",
  "But it shrinks everything, so that car is much closer than it looks.",
  "[amazed] In the US, the driver's side mirror is flat, with no warning at all."],
 "b3_05_pencil": [
  "[curious] Why does every pencil have six sides? Why not four? Or zero?",
  "[confident] Tradition? Not even close.",
  "[mysterious] Six sides solve three problems at once.",
  "A round pencil rolls right off your desk.",
  "[dramatic] Six flat sides stop it rolling,",
  "and your three gripping fingers each get a flat spot to hold.",
  "[amazed] And hexagons pack with zero gaps, so factories get more pencils from the same wood."],
 "b3_04_tape_measure": [
  "[curious] Your tape measure hook is loose.",
  "[warm] Give it a wiggle. That's not wear and tear.",
  "[mysterious] That wobble is on purpose.",
  "[dramatic] The hook slides exactly its own thickness, about one millimeter.",
  "Hook it on an edge,",
  "or push it against a wall,",
  "[amazed] and both measurements come out exactly right. That's the real reason"],
 "b3_07_kitchen_features": [
  "[excited] Four hidden kitchen features you've been ignoring.",
  "[intrigued] Number four. Push in the tabs on the end of your foil box, and the roll stops jumping out.",
  "[intrigued] Number three. The hole in your pasta spoon drains the water,",
  "and lots of people use it to measure one serving of spaghetti.",
  "[intrigued] Number two. A takeout box unfolds into a plate.",
  "[dramatic] Number one. The tiny hole in your pot lid lets steam out,",
  "so the lid doesn't rattle and the pot is less likely to boil over."],
}
# 23 Dec: Aakarsh heard the open last lines ("So next time someone asks...") as cut off. These three now finish the sentence, with Nev back on
# screen; the picture and the music still flow into the start. Voice: vidIQ job_d3b5a068-3676-4844-bd78-cb780f45e977, saved as the next l<i>.mp3.
END = {
 "b3_03_coin_ridges": "So next time someone asks, blame the thieves.",
 "b3_06_side_mirror": "So yes, it lies. For your own good.",
 "b3_05_pencil": "So when someone asks, you've got three answers.",
}
ORDER = ["b3_02_keyboard", "b4_01_plane_list", "b3_03_coin_ridges", "b3_06_side_mirror", "b3_05_pencil", "b3_04_tape_measure", "b3_07_kitchen_features"]
NEV = {b: "nev_" + b.split("_", 2)[2] for b in ORDER}   # img/nev_<topic>.jpg, clips/nev_<topic>.mp4
import re
def plain(t): return re.sub(r"^\[[a-z]+\]\s*", "", t)
