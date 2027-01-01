// Questions and answers for the page, three for each film that was planned ahead.
// They show up only when that film is out on YouTube. A film without an entry here gets one by itself:
// its title is the question, the first paragraph of its YouTube description is the answer.
// Same file on both pages, except that the Hindi page says "lift" for "elevator".
const FILMS = [
  { day: '2026-12-31', word: /suitcase/i, list: [
    ['Where does your suitcase go after check-in?', 'Lasers read its tag, a scanner looks inside, and fast belts carry it across the airport. At big airports it can reach 32 km/h (20 miles an hour). At your flight its tray tips, and down it goes.'],
    ['Does somebody look inside your suitcase?', 'At many airports a CT scanner does, the kind of machine hospitals use. A person checks only if something looks wrong.'],
    ['Why do some bags get lost?', 'One reason is old tags. The lasers read those too, so a bag can land in the wrong city. Peel off every old tag before you check in.'],
  ] },
  { day: '2027-01-01', word: /\bfog\b|can't see the runway/i, list: [
    ["How does a plane land when the pilots can't see the runway?", 'Two radio beams come up from the runway. One says left or right, the other says up or down. In thick fog at least two autopilots follow them and check each other.'],
    ['Why are flights late in fog if planes can land by themselves?', 'Metal bends the radio beams. So planes on the ground wait farther back, and planes in the air keep bigger gaps. London Heathrow then lands under 30 planes an hour instead of over 40.'],
    ['Who lands the plane on a normal day?', 'Almost always a pilot. About 99 landings in 100 are flown by hand.'],
  ] },
  { day: '2027-01-02', word: /elevator|\blift\b/i, list: [
    ['Can an elevator fall if a cable snaps?', "It's built not to. Elevators often hang on four to eight cables, and any one of them can hold the car. If all of them went, steel jaws under the car would grab the rails and stop it."],
    ['Does the safety brake work in a power cut?', 'Yes, it needs no electricity. If the car goes too fast, a small wheel at the top locks, its rope pulls a lever, and the steel jaws grab the rails.'],
    ['What should you do if the elevator gets stuck?', "Leave the doors alone, press the alarm and stay inside. That's the safest place."],
  ] },
  { day: '2027-01-03', word: /\btrain\b/i, list: [
    ['How does a train change tracks without a steering wheel?', "The driver can't turn it. A motor pushes two pointed rails sideways, by about the length of a phone, and the rim on each wheel follows the rail."],
    ['What if a stone gets stuck where the rails move?', "The machine checks that the rail is really closed. With a small stone in the way it won't lock, and without the lock the signal doesn't turn green."],
    ['Why does the train rattle before a station?', "Where two tracks cross, the rail has a gap on purpose, so that the wheel's rim can get through. When you hear it, you may be changing tracks."],
  ] },
  { day: '2027-01-04', word: /\bpa(y|id)\b|money/i, list: [
    ['Where is your money right after you pay by phone?', 'In India your balance changes at once, but nothing has moved between the banks yet. Only messages travel in those seconds. The banks settle later, several times a day, in one sum.'],
    ['What happens if the other bank says no?', 'The amount goes straight back to your account.'],
    ['Do you have to type your UPI PIN to receive money?', "No, never. The PIN only sends money. If somebody asks for it so that you can receive some, don't type it."],
  ] },
  { day: '2027-01-05', word: /\bbags?\b|luggage/i, list: [
    ['Why does your bag take so long after landing?', 'Nobody may go near the plane until its engines stand still and the red light under it is off. Then every bag is moved by hand, at least four times, before it reaches you.'],
    ['How long may it take until the bags come?', 'In India the rule for airlines is: the first bag on the belt within 10 minutes after the engines stop, the last one within 30.'],
    ['What if your bag never comes, or somebody took it?', "Compare the last digits on the tag with your receipt before you go. If your bag is missing, report it at the airline's desk before you leave the hall."],
  ] },
  { day: '2027-01-07', word: /\bfood\b|\bmeal\b/i, list: [
    ['Is airplane food cooked on the plane?', "No. It's cooked in a big kitchen on the ground, cooled fast and driven to the plane about two hours before takeoff. On board, the oven only warms it up."],
    ['Why does food taste bland on a plane?', 'The air pressure in the cabin is low, and then salt tastes 20 to 30 percent weaker, like when you have a cold. So the cooks add extra on purpose.'],
    ['Do both pilots eat the same meal?', 'Usually not. If one meal is bad, the other pilot is still fine.'],
  ] },
  { day: '2027-01-06', word: /cylinder/i, list: [
    ['How do you read the date on a gas cylinder?', 'In India it stands on the collar. A to D is the quarter of the year, then comes the year. If that date is past, ask for another cylinder.'],
    ['Why does cooking gas smell?', 'The gas itself has no smell. The stink is added on purpose, so that you notice a leak.'],
    ['Why does the cylinder get cold when you cook for long?', "Inside, the gas is a liquid. It boils without any fire and takes the heat for that from the cylinder's own walls."],
  ] },
  { day: '2027-01-08', word: /\bmilk\b/i, list: [
    ['Whose milk is in one packet?', "Milk from hundreds of homes. It all gets mixed in one big tanker. Of one farmer's five liters, about five drops end up in your half-liter packet."],
    ['What happens to the milk at the dairy?', "It's heated to 72°C (161°F) for 15 seconds, which kills the germs that make people ill. If it's a touch too cool, a valve sends it back to be heated again."],
    ['Why does no cream float on packet milk?', "Often the milk is pushed through a gap as thin as a hair. That breaks up the fat, so it can't float to the top."],
  ] },
  { day: '2027-01-09', word: /\bboard|sits first|two planes/i, list: [
    ['What is the fastest way to board a plane?', 'In a test with 72 people it was window seats first, every other row, then middle seats, then aisles. That took about three and a half minutes. Back rows first took almost seven.'],
    ['Why is boarding from the back so slow?', 'Everybody puts their bag up in the same spot. One person with a bag stops the whole line.'],
    ["Why don't airlines use the fastest way?", 'It splits up families, and early boarding is something many airlines sell.'],
  ] },
];

export function answersFor(title, published, text) {
  const near = (day) => Math.abs(Date.parse(published) - Date.parse(day)) < 10 * 864e5;
  const film = FILMS.find((f) => f.word.test(title) && near(f.day));
  if (film) return film.list.map(([q, a]) => ({ q, a }));
  const a = text.split(/\n\s*\n/)[0].replace(/\s*Told in Hindi[^.]*\.\s*$/i, '').trim();
  const good = a.length > 30 && a.length < 500 && !/https?:|\bad:/i.test(a);
  return good ? [{ q: title.split(' | ')[0].trim(), a }] : [];
}
