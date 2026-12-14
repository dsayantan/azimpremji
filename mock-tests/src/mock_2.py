def Q(q, correct, wrongs, pos, exp):
    opts = list(wrongs)
    opts.insert(pos, correct)
    return {"q": q, "opts": opts, "ans": pos, "exp": exp}

P1 = ("<p>In the dry plains of western India, the stepwell was once as familiar as the village temple. "
"Where rivers ran only in the monsoon, communities dug down instead of out, carving long flights of steps into "
"the earth so that people could walk to the water as it rose and fell with the seasons. Rulers, merchants and "
"even widows with modest savings paid for these structures, and many were named after the donors, so that a "
"stepwell became a kind of public gift.</p>"
"<p>Yet a stepwell was never only a well. Its pillared galleries stayed several degrees cooler than the "
"scorching surface, and travellers on the old caravan routes rested there through the heat of the day. Women "
"gathered at the lower landings to draw water and to exchange news, and festivals were held on the broad "
"platforms. The ornate carvings of deities, dancers and musicians that cover many walls suggest that the "
"builders saw the well as a sacred as well as a practical space.</p>"
"<p>The decline came quickly. When piped supply and motor pumps arrived in the twentieth century, nobody needed "
"to climb down to fetch water, and the wells were left to silt, crumble or serve as rubbish pits. Only in "
"recent decades have historians, architects and local volunteers begun to clean and restore them. Their "
"efforts are not merely nostalgic: a restored stepwell can recharge groundwater and remind a town that its "
"past had answers to the problem of scarcity that the present is still searching for.</p>")

P2 = ("<p>Walk along the muddy edge of a tropical coast and you may find a tangle of stilt-like roots rising out of "
"the salty water. These are mangroves, among the few trees able to survive where land and sea meet. Their roots "
"filter salt, and their arching shapes slow the incoming tide, so that silt settles around them and slowly "
"builds new ground.</p>"
"<p>Mangrove forests are nurseries for the sea. Young fish, crabs and prawns shelter among the roots, safe from "
"larger predators, before moving into open water as adults. Fishing communities nearby depend on this hidden "
"abundance, even if they never think of the forest as part of their livelihood. The trees also lock away "
"carbon in their waterlogged soil at rates far higher than most inland forests.</p>"
"<p>Perhaps their most valued service is protection. A dense belt of mangroves acts as a buffer, breaking the "
"force of storm waves and reducing the distance a cyclone surge can travel inland. Studies after several "
"major storms have found that villages behind intact mangroves suffered far less damage than those on "
"cleared shores. Despite this, vast areas have been converted into shrimp farms, ports and tourist resorts, "
"because the short-term profit is easy to count while the slow work of the forest is not.</p>"
"<p>Some coastal districts are now replanting mangroves, but conservationists warn that planting is no "
"substitute for protecting what already stands. A mature forest, with its tangled roots and rich soil, "
"cannot be rebuilt in a season.</p>")

rc1 = [
 Q("What is the main idea of the passage?", "Stepwells were important social and cultural spaces as well as sources of water, and deserve restoration.",
   ["Stepwells were built only by kings to display their wealth.", "Piped water supply has improved life in every Indian village.", "Carving was the most difficult skill of ancient builders."], 0,
   "Paras 1-3 show stepwells as water source, resting place, meeting place and sacred site, then argue for their restoration."),
 Q("The word \"ornate\" as used in the passage most nearly means:", "elaborately decorated", ["very old", "dangerously deep", "plain and simple"], 2,
   "Carvings of deities, dancers and musicians describe richly decorated walls: ornate = elaborately decorated."),
 Q("According to the passage, why did stepwells fall into neglect?", "Piped water and motor pumps made it unnecessary to fetch water from them.",
   ["They were destroyed by floods in the monsoon.", "Their donors demanded that they be closed.", "Travellers stopped using the caravan routes entirely."], 1,
   "Para 3: once piped supply and pumps arrived, nobody needed to climb down, so wells were left to silt and crumble."),
 Q("Which of the following is NOT mentioned as a use of the stepwell?", "A place for holding courts of law", ["A cool resting place for travellers", "A place where women exchanged news", "A platform for festivals"], 0,
   "Rest, news-sharing and festivals are all stated in para 2; courts of law are never mentioned."),
 Q("The author's attitude toward the restoration of stepwells is best described as:", "appreciative and hopeful", ["indifferent", "scornful", "alarmed and hopeless"], 3,
   "The author calls the efforts more than nostalgic and says restored wells can recharge groundwater: approving and hopeful."),
]
rc2 = [
 Q("The passage is mainly about:", "the ecological and protective value of mangroves and the need to conserve them", ["how shrimp farming should be expanded", "the history of tropical fishing villages", "the causes of cyclones"], 1,
   "Each paragraph lists a service of mangroves (nursery, carbon store, protection) and the final paragraphs stress conservation."),
 Q("In the passage, \"buffer\" most nearly means:", "something that absorbs and softens a shock", ["a source of salt", "a kind of root", "a fishing net"], 3,
   "A buffer of mangroves breaks the force of waves, i.e. it cushions the shock."),
 Q("Why do mangroves help build new land?", "Their roots slow the tide so that silt settles around them.", ["They release soil from their leaves.", "They pull the sea back from the coast.", "They filter salt from the clouds."], 2,
   "Para 1: arching roots slow the tide, silt settles and slowly builds ground."),
 Q("Which inference is best supported by the passage?", "Clearing mangroves is likely to increase storm damage to nearby villages.", ["Mangrove forests grow faster than any inland forest.", "Shrimp farms are always unprofitable.", "Cyclones occur only where mangroves are absent."], 0,
   "Villages behind intact mangroves suffered less damage, so clearing them would be expected to raise damage."),
 Q("According to the author, why are mangroves often cleared?", "The profit from conversion is easy to count while the forest's slow benefits are not.", ["Mangroves cannot survive in salty water.", "Fishing communities request their removal.", "Replanting is cheaper than protecting."], 1,
   "Para 3 states the reason directly: short-term profit is easy to count, the forest's work is not."),
]

gr = [
 Q("Choose the correct option: Neither the teacher nor the students ____ aware of the change in the timetable.", "were", ["was", "is", "has been"], 2,
   "With neither...nor the verb agrees with the nearer subject, 'students' (plural); past context gives 'were'."),
 Q("By the time we reached the station, the train ____.", "had left", ["has left", "leaves", "will have left"], 0,
   "An earlier past action before 'reached' takes the past perfect: had left."),
 Q("Fill in the blank: She is allergic ____ pollen.", "to", ["with", "against", "from"], 3,
   "The adjective 'allergic' takes the preposition 'to'."),
 Q("The idiom \"to burn the midnight oil\" means:", "to work or study late into the night", ["to waste fuel", "to start a fire", "to wake up very early"], 1,
   "The phrase is figurative for working late, as with a lamp lit long after dark."),
 Q("Choose the correct indirect speech: He said, \"I am tired.\"", "He said that he was tired.", ["He said that I am tired.", "He said that he is being tired.", "He said that I was tired."], 2,
   "In reported speech the pronoun I becomes he and present 'am' shifts to past 'was'."),
]

qr = [
 Q("What is the amount if Rs 7,500 is lent at 8% simple interest per annum for 3 years?", "Rs 9,300", ["Rs 9,000", "Rs 9,600", "Rs 9,800"], 0,
   "SI = 7500*8*3/100 = 1800; amount = 7500 + 1800 = Rs 9,300."),
 Q("The compound interest on Rs 10,000 at 10% per annum for 2 years (compounded annually) is:", "Rs 2,100", ["Rs 2,000", "Rs 2,200", "Rs 1,900"], 1,
   "Amount = 10000*1.1^2 = 12100; CI = 12100 - 10000 = Rs 2,100."),
 Q("The difference between compound interest and simple interest on Rs 5,000 at 10% per annum for 2 years is:", "Rs 50", ["Rs 25", "Rs 100", "Rs 10"], 2,
   "For 2 years, difference = P(r/100)^2 = 5000*(0.1)^2 = Rs 50."),
 Q("20 litres of milk costing Rs 40 per litre is mixed with 30 litres costing Rs 50 per litre. The cost per litre of the mixture is:", "Rs 46", ["Rs 45", "Rs 44", "Rs 48"], 3,
   "Total cost = 800 + 1500 = 2300; volume 50 L; 2300/50 = Rs 46."),
 Q("A 40-litre mixture has milk and water in the ratio 3 : 2. How much water must be added to make the ratio 3 : 4?", "16 litres", ["12 litres", "20 litres", "8 litres"], 0,
   "Milk = 24 L, water = 16 L. For 3:4 water must be 32 L, so add 16 L."),
 Q("A can finish a job in 12 days and B in 18 days. Working together they finish it in:", "7.2 days", ["7 days", "6 days", "8 days"], 1,
   "Rate = 1/12 + 1/18 = 5/36 per day; time = 36/5 = 7.2 days."),
 Q("A and B together finish a task in 10 days, and A alone can do it in 15 days. B alone will take:", "30 days", ["25 days", "20 days", "35 days"], 0,
   "B's rate = 1/10 - 1/15 = 1/30, so 30 days."),
 Q("The average of five numbers is 24. If one number is removed, the average of the remaining four is 22. The removed number is:", "32", ["28", "30", "36"], 2,
   "Sum of five = 120; sum of four = 88; removed number = 120 - 88 = 32."),
 Q("A class has 30 students with average marks 60 and another class has 20 students with average 70. The average marks of all 50 students is:", "64", ["65", "63", "66"], 3,
   "(30*60 + 20*70)/50 = (1800 + 1400)/50 = 64."),
 Q("Find the next term: 3, 8, 18, 38, 78, ?", "158", ["156", "160", "148"], 1,
   "Each term = 2*(previous) + 2: 2*78 + 2 = 158."),
 Q("Find the next term: 2, 6, 12, 20, 30, ?", "42", ["40", "44", "36"], 0,
   "Terms are n(n+1); differences 4,6,8,10,12, so 30 + 12 = 42."),
 Q("At simple interest a sum doubles itself in 8 years. In how many years will it become three times itself?", "16 years", ["12 years", "20 years", "24 years"], 2,
   "Interest equal to P in 8 years means P per 8 years; to gain 2P takes 16 years."),
]

lr = [
 Q("Five friends P, Q, R, S, T sit in a row facing north. R sits in the middle, P is immediately to the left of R, T is not adjacent to R, and S sits to the left of Q. Who are the neighbours of S?", "R and Q", ["P and R", "T and P", "Q only"], 1,
   "R is 3rd and P 2nd. T cannot be next to R, so T takes seat 1; S is left of Q, so S is 4th and Q 5th. Order: T P R S Q, so S sits between R and Q."),
 Q("A is taller than B, B is taller than D, C is shorter than D, and E is taller than A. Who is in the middle when arranged by height?", "B", ["A", "D", "C"], 2,
   "Order tallest to shortest: E > A > B > D > C; the third is B."),
 Q("In a certain code PLANT is written as QNDRY. How is WATER written in that code?", "XCWIW", ["XBVHV", "XCXIW", "XCWHW"], 3,
   "Letters are shifted by +1, +2, +3, +4, +5: W->X, A->C, T->W, E->I, R->W."),
 Q("In a language, 'sun moon star' is 'ka li mo', 'moon rain' is 'li ne', and 'star cloud rain' is 'mo ne ta'. What is the code for 'sun'?", "ka", ["li", "mo", "ta"], 0,
   "moon=li (common to 1 and 2), star=mo (1 and 3); so in statement 1 the remaining word 'ka' is sun."),
 Q("Statements: All poets are dreamers. Some dreamers are teachers. Conclusions: I. Some teachers are poets. II. Some dreamers are poets. Which follows?", "Only II follows", ["Only I follows", "Both I and II follow", "Neither follows"], 1,
   "All poets are dreamers gives 'some dreamers are poets' by conversion. Nothing links teachers and poets, so I does not follow."),
]

di = [
 {"title": "Chart 1 — Budget of a school fest (total Rs 2,40,000)",
  "chart": {"type": "pie", "labels": ["Food", "Stage", "Decoration", "Publicity", "Prizes", "Miscellaneous"], "values": [30, 25, 15, 12, 10, 8]},
  "qs": [
   Q("How much more money was spent on food than on decoration?", "Rs 36,000", ["Rs 72,000", "Rs 30,000", "Rs 24,000"], 3,
     "Difference = (30% - 15%) of 2,40,000 = 15% of 2,40,000 = Rs 36,000."),
   Q("The central angle of the sector for Publicity is:", "43.2 degrees", ["36 degrees", "48 degrees", "45 degrees"], 0,
     "12% of 360 = 43.2 degrees."),
  ]},
 {"title": "Table 2 — Grain production of a district (thousand tonnes)",
  "chart": {"type": "table", "header": ["Year", "Wheat", "Rice"], "rows": [["2019", "120", "90"], ["2020", "135", "99"], ["2021", "150", "108"], ["2022", "144", "126"]]},
  "qs": [
   Q("The percentage increase in rice production from 2019 to 2021 was:", "20%", ["18%", "22%", "15%"], 2,
     "(108 - 90)/90 = 18/90 = 20%."),
   Q("In which year was wheat the largest share of total production (wheat + rice)?", "2021", ["2019", "2020", "2022"], 1,
     "Shares: 2019 57.1%, 2020 57.7%, 2021 58.1%, 2022 53.3%. Highest is 2021."),
  ]},
]

hu = [
 Q("The Harappan city of Lothal is best known for its:", "dockyard", ["great granary", "stupa", "rock-cut temple"], 2,
   "Lothal (Gujarat) has the famous brick dockyard, evidence of maritime trade."),
 Q("After the Kalinga war, Emperor Ashoka adopted a policy of:", "Dhamma, or moral conquest", ["expanding his empire by force", "banning all trade", "abolishing the post of ministers"], 0,
   "Distressed by the war's violence, he turned to Dhamma, as recorded in his edicts."),
 Q("The 1919 Rowlatt Act was widely opposed because it:", "allowed detention without trial", ["raised land revenue", "banned Indian-language schools", "introduced separate electorates"], 1,
   "It let the government jail suspects without trial, provoking the Satyagraha and the protests of 1919."),
 Q("The press is often called the 'Fourth Estate' because it:", "acts as a watchdog on those in power", ["owns the government", "writes the laws", "decides court judgments"], 3,
   "The phrase describes the press as an independent check on power alongside the other estates."),
 Q("\"The wind whispered through the trees\" is an example of:", "personification", ["simile", "alliteration only", "hyperbole"], 0,
   "A human action (whispering) is given to the wind: personification."),
]

ss = [
 Q("The opportunity cost of spending an evening at a concert is:", "the value of the next best alternative given up", ["the price of the ticket only", "zero if the ticket is free", "the total income of the person"], 1,
   "Opportunity cost is the next best alternative forgone, including time."),
 Q("GDP measures:", "the value of final goods and services produced within a country in a year", ["the total savings of citizens", "the government's yearly budget", "the number of people employed"], 0,
   "Gross Domestic Product is the market value of all final goods and services produced in the domestic territory."),
 Q("The process by which individuals learn the norms and values of their society is called:", "socialisation", ["secularisation", "urbanisation", "stratification"], 1,
   "Socialisation is the lifelong learning of society's norms; the other terms mean different things."),
 Q("Pavlov's experiment with dogs and a bell demonstrated:", "operant conditioning", ["observational learning", "insight learning", "classical conditioning"], 3,
   "A neutral stimulus (bell) paired with food produced salivation: classical conditioning."),
 Q("A sustained rise in the general price level of an economy is called:", "inflation", ["deflation", "recession", "devaluation"], 2,
   "Inflation is a persistent rise in the general price level."),
]

sc = [
 Q("A 2 kg body accelerates at 3 m/s^2. The net force on it is:", "6 N", ["1.5 N", "5 N", "9 N"], 2,
   "F = ma = 2*3 = 6 N."),
 Q("The pH of 0.001 M hydrochloric acid is:", "3", ["1", "11", "2"], 0,
   "HCl is strong, [H+] = 10^-3, pH = 3."),
 Q("Aerobic respiration in a cell takes place mainly in the:", "mitochondria", ["ribosomes", "Golgi body", "chloroplast"], 1,
   "Mitochondria hold the enzymes for the Krebs cycle and electron transport."),
 Q("The derivative of x^3 at x = 2 is:", "12", ["8", "6", "4"], 2,
   "d/dx x^3 = 3x^2; at x = 2 this is 3*4 = 12."),
 Q("A wave has frequency 50 Hz and wavelength 4 m. Its speed is:", "200 m/s", ["12.5 m/s", "54 m/s", "100 m/s"], 3,
   "v = f*lambda = 50*4 = 200 m/s."),
]

TEST = {"n": 2, "title": "Mock Test 2", "minutes": 90, "sections": [
 {"id": "rc", "name": "Part A \u2014 Reading Comprehension", "topic": "rc", "groups": [
   {"title": "Passage 1 \u2014 The Stepwells of Western India", "text": P1, "qs": rc1},
   {"title": "Passage 2 \u2014 Mangroves: Forests at the Water's Edge", "text": P2, "qs": rc2}]},
 {"id": "gr", "name": "Part A \u2014 Grammar & Language", "topic": "gr", "groups": [{"qs": gr}]},
 {"id": "qr", "name": "Part B \u2014 Quantitative Reasoning", "topic": "qr", "groups": [{"qs": qr}]},
 {"id": "lr", "name": "Part B \u2014 Logical Reasoning", "topic": "lr", "groups": [{"qs": lr}]},
 {"id": "di", "name": "Part B \u2014 Data Interpretation", "topic": "di", "groups": di},
 {"id": "hu", "name": "Part C \u2014 Humanities Domain", "topic": "hu", "groups": [{"qs": hu}]},
 {"id": "ss", "name": "Part C \u2014 Social Science Domain", "topic": "ss", "groups": [{"qs": ss}]},
 {"id": "sc", "name": "Part C \u2014 Science Domain", "topic": "sc", "groups": [{"qs": sc}]},
]}
