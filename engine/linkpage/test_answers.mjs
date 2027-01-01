// Every planned title of both channels must bring its three answers; a later film one from YouTube's text; a wrong day none of ours.
import { answersFor as en } from './site/netlify/answers.mjs';
import { answersFor as hi } from './site_hi/netlify/answers.mjs';
const plan = [
 ['2026-12-31','Where Does Your Suitcase Go After Check-In?','Where Does Your Suitcase Go After Check-In? | Explained in Hindi','suitcase'],
 ['2027-01-01',"The Pilots Can't See the Runway. The Plane Lands Anyway.","How Planes Land in Fog When Pilots Can't See | Explained in Hindi",'pilots'],
 ['2027-01-02','What Really Happens If an Elevator Cable Snaps?','If the Lift Cable Breaks, This Wheel Saves You | Explained in Hindi','cable'],
 ['2027-01-03','A Train Has No Steering Wheel. So How Does It Turn?','How a Train Changes Its Track, Seen From Below | Explained in Hindi','train'],
 ['2027-01-04',"Your Phone Says Paid. Did the Money Really Move?",'Where Is Your Money Right After You Pay? | UPI Explained in Hindi','money'],
 ['2027-01-05','Your Plane Has Landed. Why Does Your Bag Take So Long?','Plane Landed. So Where Is Your Bag? | Explained in Hindi','belt'],
 ['2027-01-07','Airplane Food in Reverse: From Your Fork Back to the Kitchen','Why Flight Food Tastes Bland, Told Backward | Explained in Hindi','food'],
 ['2027-01-06',"I'm Your Gas Cylinder, and You Never Read My Date",'The Life of a Gas Cylinder, in Its Own Words | Explained in Hindi','cylinder'],
 ['2027-01-08',"We Dyed One Farmer's Milk Blue to See Where It Goes",'How Many Homes Are in One Milk Packet? | Explained in Hindi','milk'],
 ['2027-01-09','The Way We Board Planes Is the Slowest One Tested','Two Planes, One Clock: Who Sits First? | Explained in Hindi','board'],
];
let bad = 0;
for (const [d, e, h, w] of plan) for (const [f, t] of [[en, e], [hi, h]]) {
  const r = f(t, d + 'T15:00:15+00:00', ''); const ok = r.length === 3 && r.some(x => (x.q + x.a).toLowerCase().includes(w));
  if (!ok) { bad++; console.log('WRONG', t, r.map(x => x.q)); }
}
const text = 'A tiny ball keeps the ink from drying out. Told in Hindi, with English captions.\n\nPen or pencil? 👇\n\nSources: x';
console.log('later film:', JSON.stringify(hi('Why Your Pen Needs a Hole | Explained in Hindi', '2027-01-12T08:00:00Z', text)));
console.log('link in the text:', JSON.stringify(en('Something', '2027-01-12T08:00:00Z', 'Look here https://example.com for the whole long text of it')), '| same word weeks later:', JSON.stringify(en('Why Milk Is White', '2027-02-02T15:00:00Z', 'Tiny drops of fat throw all the light back at you, that is why it looks white.')));
console.log(bad ? bad + ' wrong' : 'all 20 titles bring their own three answers');
