# Mock Test 1 -- original content. Science/technology + society passages; QR: percent, ratio, profit/loss, speed-time;
# LR: syllogisms, Venn, necessary/sufficient conditions.

def Q(q, right, wrongs, a, exp):
    opts = list(wrongs)
    opts.insert(a, right)
    assert len(opts) == 4
    return {"q": q, "opts": opts, "ans": a, "exp": exp}

P1 = ("<p>Every winter, northern towns face the same awkward arithmetic: demand for heating peaks just when the sun is weakest. "
"Wind farms, meanwhile, often produce more electricity at night than anyone needs, and operators sometimes pay to switch turbines off. "
"Engineers in one small town have tried to bridge this gap with something almost embarrassingly humble: a steel silo filled with sand.</p>"
"<p>When surplus electricity is available, resistance heaters warm air to about 500&deg;C and blow it through the sand, which absorbs the heat "
"much as a stone wall absorbs the afternoon sun. The silo is so well insulated that it loses only a few per cent of its energy in a month. "
"In the cold months the process is reversed: water pipes run through the hot sand, and the town's homes are warmed through its existing heating network.</p>"
"<p>The attraction lies in what the system leaves out. Sand is cheap, nonflammable and found nearly everywhere; there is no lithium to be mined, "
"no cobalt to be shipped across oceans, and the material does not degrade after thousands of cycles. A chemical battery stores electricity for hours "
"at a high price per unit; the sand store holds heat for weeks at a fraction of it.</p>"
"<p>There is, however, a catch. Heat is a poor currency. Converting it back into electricity wastes more than half of it, so sand stores make sense "
"chiefly where the final need is warmth itself, as in homes, laundries and food factories. The designers do not claim to have replaced the battery. "
"&ldquo;We were never trying to build a better phone,&rdquo; one of them said. &ldquo;We are trying to stop wasting a good wind.&rdquo;</p>")

P2 = ("<p>Ask a grandparent where they met their closest friends and the answer is rarely an app. It is more likely to be a tea stall, a temple step, "
"a park bench or the corner where the cricket game never quite ended. Sociologists call such places &lsquo;third places&rsquo;: neither home nor workplace, "
"but somewhere a person can drop in without an invitation or an appointment.</p>"
"<p>Over the past two decades many cities have quietly erased them. Land is expensive, so the vacant plot becomes an apartment block; the tea stall is "
"moved on by a widened road; the playground is fenced off after complaints about noise. A survey of forty neighbourhoods in one metropolitan region found "
"that residents of those with at least two accessible shared spaces were nearly twice as likely to know the names of five neighbours as those living in "
"neighbourhoods with none. They were also more likely to say they would lend money in an emergency, or watch an unwell neighbour's child.</p>"
"<p>None of this proves that benches create friendship. Perhaps sociable people choose to live where benches exist. But researchers point to a simple "
"mechanism: repeated, unplanned encounters. We trust people we see often, even before we speak to them. Remove the places where people can simply be seen, "
"and trust must be built entirely through deliberate effort, which busy people rarely make.</p>"
"<p>Planners are beginning to respond. Some cities now require developers to set aside a small share of each project as public space; others have opened "
"school grounds after hours. The cost is modest. The benefit, if the research holds, is a community able to help itself in a crisis.</p>")

rc1 = [
 Q("Which of the following best summarises the passage?",
   "A cheap sand-based store can keep surplus renewable power as heat for months, but it suits heating needs rather than electricity.",
   ["Sand batteries will soon replace lithium batteries in phones and electric cars.",
    "Wind farms are unreliable and should be replaced by heating systems that use sand.",
    "Northern towns should stop using electricity for heating altogether."], 1,
   "The passage presents the sand store as cheap, long-lasting heat storage and stresses that it is limited to uses where heat itself is the goal."),
 Q("The word &lsquo;surplus&rsquo; in the second paragraph most nearly means:", "excess", ["scarce", "stored", "costly"], 0,
   "Surplus electricity is what is left over beyond demand, i.e. an excess."),
 Q("Which of the following is NOT given in the passage as an advantage of the sand store?",
   "It converts stored energy back into electricity very efficiently.",
   ["It needs no imported metals such as cobalt.", "The material does not degrade after thousands of cycles.", "The sand used is cheap and nonflammable."], 2,
   "The passage says converting heat back to electricity wastes more than half of it, which is a drawback, not an advantage."),
 Q("A town that needs mainly electricity, not warmth, would find a sand store unsuitable because:",
   "turning the stored heat back into electricity wastes more than half of it",
   ["the sand loses most of its heat within a few days", "sand cannot be heated above 100&deg;C", "wind farms cannot supply the surplus power"], 3,
   "The 'catch' paragraph says heat is a poor currency: reconversion to electricity loses over half the energy."),
 Q("The designer's remark, &ldquo;We were never trying to build a better phone,&rdquo; mainly suggests that:",
   "the sand store serves a different and narrower purpose than a chemical battery",
   ["the designers dislike mobile phones", "chemical batteries are cheaper than sand stores", "the project has failed to meet its goals"], 0,
   "A phone needs compact, rechargeable electricity; the sand store is meant for bulk heat, so it is not competing in the same field."),
]
rc2 = [
 Q("As used in the passage, a &lsquo;third place&rsquo; is:",
   "a public place, neither home nor workplace, where one can drop in without an appointment",
   ["a place that is the third most visited in a city", "a workplace where people meet socially", "a room in a house reserved for guests"], 2,
   "The first paragraph defines it directly: neither home nor workplace, open to drop-in visits."),
 Q("According to the survey, residents of neighbourhoods with at least two accessible shared spaces were:",
   "nearly twice as likely to know the names of five neighbours",
   ["twice as likely to own their homes", "more likely to move to another city", "less likely to lend money in an emergency"], 1,
   "The second paragraph states this finding explicitly."),
 Q("The author writes &ldquo;None of this proves that benches create friendship&rdquo; because:",
   "the survey shows an association, and sociable people may simply choose such neighbourhoods",
   ["the survey included too few neighbourhoods", "benches are rarely used in modern cities", "friendship cannot be measured at all"], 3,
   "The next sentence offers the alternative explanation: sociable people may choose to live near shared spaces (correlation, not causation)."),
 Q("The mechanism researchers propose for the findings is that:",
   "repeated, unplanned encounters build trust",
   ["shared spaces raise property prices", "planners organise social events", "people avoid strangers in public spaces"], 0,
   "The third paragraph: we trust people we see often, even before we speak to them."),
 Q("Which step would the author most probably support?",
   "Requiring developers to reserve a small share of each project as public space",
   ["Fencing off playgrounds to reduce noise", "Replacing tea stalls with apartment blocks", "Widening roads to reduce crowding"], 1,
   "The last paragraph describes such rules approvingly as low-cost with a potentially large benefit."),
]

gr = [
 Q("Neither the manager nor the employees ___ aware of the change in the schedule.", "were", ["was", "is", "has been"], 2,
   "With 'neither...nor' the verb agrees with the nearer subject, 'employees' (plural); past context gives 'were'."),
 Q("By the time we reached the station, the train ___.", "had left", ["has left", "leaves", "was leaving"], 0,
   "Two past events: the earlier one (train leaving) takes the past perfect."),
 Q("Choose the grammatically correct sentence.", "My sister is senior to me by two years.",
   ["My sister is senior than me by two years.", "My sister is more senior than me by two years.", "My sister is senior from me by two years."], 3,
   "'Senior', 'junior', 'superior', 'inferior' take 'to', not 'than'."),
 Q("He has been suffering ___ fever since Monday.", "from", ["with", "by", "of"], 1,
   "The verb 'suffer' takes the preposition 'from' for an illness."),
 Q("The principal, along with the teachers, ___ attending the meeting this afternoon.", "is", ["are", "were", "have been"], 0,
   "'Along with' does not make the subject plural; the singular subject 'principal' takes 'is'."),
]

qr = [
 Q("The price of a bag is Rs 800. It is raised by 25% and then reduced by 20%. The final price is:", "Rs 800", ["Rs 900", "Rs 750", "Rs 1,000"], 1,
   "800 &times; 1.25 = 1000; 1000 &times; 0.80 = 800. A 25% rise followed by a 20% fall cancels out."),
 Q("A : B = 3 : 5 and B : C = 2 : 3. If Rs 6,200 is divided among A, B and C in the ratio A : B : C, A's share is:", "Rs 1,200", ["Rs 1,000", "Rs 1,500", "Rs 1,860"], 2,
   "A : B = 6 : 10 and B : C = 10 : 15, so A : B : C = 6 : 10 : 15 (sum 31). A = 6/31 &times; 6200 = Rs 1,200."),
 Q("The cost price of 40 articles equals the selling price of 32 articles. The profit per cent is:", "25%", ["20%", "28%", "30%"], 3,
   "Let CP of one article be 1: CP of 40 = 40 = SP of 32, so SP of one = 1.25. Profit = 25%."),
 Q("A car travels 360 km, the first half at 60 km/h and the second half at 90 km/h. Its average speed for the whole trip is:", "72 km/h", ["75 km/h", "70 km/h", "78 km/h"], 0,
   "Times: 180/60 = 3 h and 180/90 = 2 h; total 5 h. Average = 360/5 = 72 km/h (not the simple mean 75)."),
 Q("A town of 50,000 people grows by 10% in one year and then falls by 10% the next. Its population now is:", "49,500", ["50,000", "49,000", "50,500"], 1,
   "50000 &times; 1.1 = 55000; 55000 &times; 0.9 = 49,500."),
 Q("Two trains of lengths 150 m and 100 m run on parallel tracks in opposite directions at 54 km/h and 36 km/h. They take how long to cross each other completely?",
   "10 s", ["8 s", "12 s", "15 s"], 2,
   "Relative speed = 90 km/h = 25 m/s. Distance = 250 m. Time = 250/25 = 10 s."),
 Q("A 40-litre mixture of milk and water is in the ratio 3 : 1. How much water must be added to make the ratio 1 : 1?", "20 litres", ["10 litres", "15 litres", "30 litres"], 3,
   "Milk = 30 L, water = 10 L. For equal parts water must be 30 L, so add 20 L."),
 Q("The pass mark in an examination is 40% of 750. A student who scored 252 marks fails by:", "48 marks", ["38 marks", "52 marks", "60 marks"], 0,
   "Pass mark = 0.40 &times; 750 = 300. 300 &minus; 252 = 48."),
 Q("Two successive discounts of 20% and 10% are equal to a single discount of:", "28%", ["30%", "25%", "27%"], 1,
   "Net multiplier = 0.8 &times; 0.9 = 0.72, so the discount is 28%."),
 Q("Pipe A can fill a tank in 12 hours and pipe B in 18 hours. Opened together, they fill the tank in:", "7 h 12 min", ["7 h 30 min", "6 h", "7 h"], 2,
   "Rate = 1/12 + 1/18 = 5/36 per hour, so time = 36/5 = 7.2 h = 7 h 12 min."),
 Q("A boat goes at 12 km/h in still water and the stream flows at 3 km/h. It goes 45 km downstream and returns. The total time for the round trip is:", "8 hours", ["7 hours", "9 hours", "6 hours"], 3,
   "Downstream speed 15 km/h: 45/15 = 3 h. Upstream speed 9 km/h: 45/9 = 5 h. Total 8 h."),
 Q("The simple interest on Rs 8,000 for 4 years at 7.5% per annum is:", "Rs 2,400", ["Rs 2,000", "Rs 2,800", "Rs 3,000"], 0,
   "SI = 8000 &times; 7.5 &times; 4 / 100 = Rs 2,400."),
]

lr = [
 Q("Statements: All engineers are graduates. Some graduates are artists.<br>Conclusions: I. Some engineers are artists. II. Some artists are graduates.",
   "Only conclusion II follows", ["Only conclusion I follows", "Both follow", "Neither follows"], 2,
   "'Some graduates are artists' converts to 'Some artists are graduates' (II). The engineers' circle need not overlap the artists' part of graduates, so I does not follow."),
 Q("Statements: No poet is a mathematician. All mathematicians are logicians.<br>Conclusions: I. No poet is a logician. II. Some logicians are not poets.",
   "Only conclusion II follows", ["Only conclusion I follows", "Both follow", "Neither follows"], 3,
   "The mathematicians are logicians and none is a poet, so some logicians are not poets (II). Poets could still overlap other logicians, so I fails."),
 Q("Which diagram best represents the relation between Fruits, Mangoes and Vegetables?",
   "A large circle Fruits containing a smaller circle Mangoes; a separate circle Vegetables outside both",
   ["Three separate circles", "Mangoes containing Fruits; Vegetables separate", "Fruits and Vegetables overlapping, with Mangoes inside Vegetables"], 0,
   "Every mango is a fruit (inside), and mangoes are not vegetables, so Vegetables lies outside."),
 Q("Rule: A student can sit the final exam only if her attendance is at least 75%. Meera sat the final exam. Which must be true?",
   "Meera's attendance was at least 75%", ["Meera's attendance was exactly 75%", "Every student with 75% attendance sat the exam", "Meera has scored above 75% marks"], 1,
   "'Only if' states a necessary condition: sitting the exam requires 75% attendance. It is not sufficient, so the other options do not follow."),
 Q("If it rains, the match is cancelled. The match was NOT cancelled. Which is certainly true?",
   "It did not rain", ["It rained but the match went on", "It may or may not have rained", "The match was postponed"], 2,
   "The contrapositive of 'rain &rarr; cancelled' is 'not cancelled &rarr; no rain'."),
]

di = [
 {"title": "Chart 1 &mdash; Cars produced (in hundreds) by two plants", "chart": {"type": "bar", "labels": ["Jan", "Feb", "Mar", "Apr"],
   "series": {"Plant A": [120, 150, 135, 180], "Plant B": [100, 140, 160, 150]}, "ylabel": "Cars produced"}, "qs": [
   Q("What was the combined production of the two plants in March?", "295", ["285", "310", "275"], 1,
     "Plant A 135 + Plant B 160 = 295."),
   Q("By what percentage did Plant A's production rise from January to April?", "50%", ["40%", "60%", "45%"], 0,
     "(180 &minus; 120)/120 = 0.5 = 50%.")]},
 {"title": "Table 2 &mdash; Students enrolled and passed in a school", "chart": {"type": "table", "header": ["Year", "Enrolled", "Passed"],
   "rows": [["2019", "800", "600"], ["2020", "900", "720"], ["2021", "1000", "850"], ["2022", "1200", "900"]]}, "qs": [
   Q("In which year was the pass percentage the highest?", "2021", ["2019", "2020", "2022"], 2,
     "Pass %: 2019 75, 2020 80, 2021 85, 2022 75. Highest is 2021."),
   Q("By what percentage did enrolment grow from 2019 to 2022?", "50%", ["33.3%", "40%", "60%"], 3,
     "(1200 &minus; 800)/800 = 0.5 = 50%.")]},
]

hu = [
 Q("&ldquo;The wind whispered through the trees.&rdquo; The figure of speech used is:", "personification", ["simile", "hyperbole", "alliteration"], 0,
   "The wind is given a human action (whispering), which is personification."),
 Q("The Dandi March of 1930 was a protest against the:", "salt law", ["Rowlatt Act", "Simon Commission", "partition of Bengal"], 1,
   "Gandhi marched to Dandi to break the salt law, launching the Civil Disobedience Movement."),
 Q("In media studies, &lsquo;gatekeeping&rsquo; refers to:", "editors deciding which stories reach the public",
   ["the security of a newsroom", "advertisers paying for news space", "readers writing letters to the editor"], 2,
   "Gatekeepers (editors, producers) filter and select what is published or broadcast."),
 Q("The storming of the Bastille in 1789 is associated with the:", "French Revolution", ["Russian Revolution", "American War of Independence", "Industrial Revolution"], 3,
   "The fall of the Bastille on 14 July 1789 marks a symbolic beginning of the French Revolution."),
 Q("A fire station burns down. This is an example of:", "situational irony", ["verbal irony", "metaphor", "onomatopoeia"], 0,
   "The outcome is the opposite of what one expects, which is situational irony."),
]

ss = [
 Q("A farmer grows wheat (profit Rs 35,000) on a field that could have grown sugarcane (profit Rs 40,000). The opportunity cost of growing wheat is:",
   "Rs 40,000", ["Rs 35,000", "Rs 5,000", "Rs 75,000"], 1,
   "Opportunity cost is the value of the best alternative forgone, here the sugarcane profit."),
 Q("Which is the most important agent of primary socialisation?", "family", ["peer group", "mass media", "workplace"], 0,
   "The family is where children first learn language, norms and values."),
 Q("In Pavlov's experiment, after repeated pairing, the bell alone made the dog salivate. The bell had become a:",
   "conditioned stimulus", ["unconditioned stimulus", "conditioned response", "reinforcer"], 2,
   "A neutral stimulus that comes to trigger a response through pairing is the conditioned stimulus."),
 Q("Inflation is 6% while a worker's money wage rises by 4%. The worker's real wage has:", "fallen", ["risen", "stayed the same", "doubled"], 0,
   "Prices rose faster than wages, so purchasing power fell."),
 Q("In Maslow's hierarchy, the most basic level of need is:", "physiological needs", ["esteem needs", "safety needs", "self-actualisation"], 3,
   "Food, water and sleep form the base of the pyramid."),
]

sc = [
 Q("A 4 &Omega; resistor is connected across a 12 V battery. The current is:", "3 A", ["2 A", "4 A", "48 A"], 0,
   "I = V/R = 12/4 = 3 A."),
 Q("The pH of a 0.001 M solution of HCl (a strong acid) is:", "3", ["1", "11", "0.001"], 0,
   "[H<sup>+</sup>] = 10<sup>&minus;3</sup> M, so pH = 3."),
 Q("The main site of aerobic respiration in a cell is the:", "mitochondrion", ["ribosome", "nucleus", "Golgi body"], 2,
   "Krebs cycle and the electron-transport chain occur in the mitochondrion."),
 Q("If 3 is a root of x<sup>2</sup> &minus; 7x + k = 0, then k =", "12", ["9", "10", "21"], 3,
   "9 &minus; 21 + k = 0, so k = 12 (the other root is 4)."),
 Q("A stone is dropped from a height of 45 m. Taking g = 10 m/s<sup>2</sup>, it reaches the ground in:", "3 s", ["4.5 s", "9 s", "2 s"], 1,
   "h = &frac12;gt<sup>2</sup> gives 45 = 5t<sup>2</sup>, so t = 3 s."),
]

TEST = {"n": 1, "title": "Mock Test 1", "minutes": 90, "sections": [
 {"id": "rc", "name": "Part A — Reading Comprehension", "topic": "rc", "groups": [
   {"title": "Passage 1 — Sand That Stores Sunshine", "text": P1, "qs": rc1},
   {"title": "Passage 2 — The Vanishing Neighbourhood Corner", "text": P2, "qs": rc2}]},
 {"id": "gr", "name": "Part A — Grammar & Language", "topic": "gr", "groups": [{"qs": gr}]},
 {"id": "qr", "name": "Part B — Quantitative Reasoning", "topic": "qr", "groups": [{"qs": qr}]},
 {"id": "lr", "name": "Part B — Logical Reasoning", "topic": "lr", "groups": [{"qs": lr}]},
 {"id": "di", "name": "Part B — Data Interpretation", "topic": "di", "groups": di},
 {"id": "hu", "name": "Part C — Humanities Domain", "topic": "hu", "groups": [{"qs": hu}]},
 {"id": "ss", "name": "Part C — Social Science Domain", "topic": "ss", "groups": [{"qs": ss}]},
 {"id": "sc", "name": "Part C — Science Domain", "topic": "sc", "groups": [{"qs": sc}]},
]}
