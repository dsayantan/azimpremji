# Mock Test 3 - original content. Numeric answers asserted below.
from fractions import Fraction as F

def Q(q, right, wrong, exp, pos):
    o = list(wrong); o.insert(pos, right)
    assert len(o) == 4 and len(set(o)) == 4, q
    return {"q": q, "opts": o, "ans": pos, "exp": exp}

# ---- numeric verification ----
assert 800*1.25*0.8 == 800
assert round(40000*1.1*1.1) == 48400
assert 40*3/5 == 24 and 40*2/5 == 16 and 24*4/3 == 32 and 32-16 == 16
assert 6*10/4 == 15
assert F(7, 10) == 1-F(3, 10)
assert sum(1 for a in range(1,7) for b in range(1,7) if a+b == 7) == 6
assert 2*6 == 12 and 6*12 == 72 and 2*(12+6) == 36
assert 22/7*49 == 154 and 2*22/7*7 == 44
assert 1250*0.8*0.9 == 900
assert F(2,3)*F(4,4) and (2*4, 3*4, 3*5) == (8, 12, 15)
assert 100-(60+45-20) == 15
hin = [120,150,175,160,200,250]; eng = [200,210,190,230,250,260]
d = [hin[i]-hin[i-1] for i in range(1,6)]; assert max(d) == 50 and d.index(50) == 4
assert eng[2]-hin[2] == 15 and (eng[5]-eng[0])/eng[0] == 0.3
boy = [40,55,35,60]; gir = [50,45,35,72]
df = [g-b for g, b in zip(gir, boy)]; assert max(df) == 12 and df.index(12) == 3
assert sum(boy) == 190 and sum(gir) == 202 and sum(gir)/4 == 50.5
assert 12/4 == 3 and 10**-2 and 3*4 == 12 and 7 == 3+4

P1 = ("<p>For most of the twentieth century, many schools across the world taught children in a language they did not speak at home. "
"A child in a mountain village might arrive on the first day of school to find that every lesson, every textbook and every instruction was in a "
"tongue she had barely heard. Teachers, many of them equally unfamiliar with the official language, often relied on repetition and memorisation. "
"Pupils learned to copy the shapes of words long before they understood what the words meant.</p>"
"<p>Research over the last few decades has made the cost of this approach hard to ignore. Children who begin learning in their home language "
"tend to grasp the idea of reading faster, because they can connect printed symbols to words they already know. Once that link is secure, "
"it transfers to a second language with surprising ease. Educators describe this as building a bridge: the first language is not an obstacle "
"to be removed but the foundation on which later languages are built. Studies of multilingual classrooms also show that pupils taught first in "
"their own language ask more questions, since they are not afraid of making mistakes in an unfamiliar tongue.</p>"
"<p>Critics raise practical objections. A single district may contain a dozen languages, and printing textbooks for each is expensive. "
"Parents, too, sometimes worry that an education in the local language will close the door to well-paid jobs that demand fluency in a "
"global language. These concerns are real, but they are not unanswerable. Programmes that introduce the second language gradually, "
"first through speech and song, then through reading, have kept both parents and children content. The aim, supporters argue, is not to "
"replace one language with another but to let a child think, question and learn in the language she knows best while she acquires "
"others at a sensible pace.</p>")
P2 = ("<p>Ask any teenager how much sleep they get and the honest answer is usually &ldquo;not enough&rdquo;. During adolescence the body's internal clock "
"shifts, so that young people feel sleepy later at night and wake later in the morning. Early school start times collide with this "
"biological change, and the result is a generation that often runs on a sleep debt, repaying it at weekends with long lie-ins that "
"only unsettle the clock further.</p>"
"<p>Psychologists have linked chronic sleep loss to more than tiredness. Students who sleep fewer than seven hours a night report more "
"irritability, find it harder to concentrate, and are more likely to describe themselves as anxious or low in mood. Sleep is when the brain "
"sorts the day's experiences, filing some away as memories and discarding others, and when this process is cut short, emotions "
"become harder to regulate. A small disagreement with a friend can feel like a disaster; a minor setback in an exam can feel like proof of failure.</p>"
"<p>Remedies need not be dramatic. Schools that moved the first bell by an hour saw fewer late arrivals and fewer visits to the "
"counsellor. At home, helpful habits include a fixed bedtime, keeping screens out of the bedroom, and avoiding strong tea or cola in the "
"evening. None of these will cure a deeper problem such as persistent depression, which needs professional help, but they remove an "
"avoidable burden. Treating sleep as part of a student's health, rather than as a luxury to be traded for extra study hours, "
"may be one of the cheapest ways to improve both wellbeing and results.</p>")

rc1 = [
 Q("According to the passage, why do children taught first in their home language often learn to read faster?",
   "They can link printed symbols to words they already know", ["They are given more textbooks than other pupils","Their teachers are better trained","They avoid learning a second language altogether"],
   "Paragraph 2 says the link between print and familiar words makes reading easier to grasp.", 0),
 Q("The 'bridge' described in the passage refers to",
   "the first language supporting later learning of other languages", ["a government scheme linking villages and schools","a translation tool used in textbooks","a gap between rich and poor schools"],
   "The passage says the first language is a foundation on which later languages are built.", 1),
 Q("Which of the following is a practical objection raised by critics?",
   "Printing books in many local languages is expensive", ["Children refuse to speak their home language","Teachers dislike using songs in class","Home-language schooling slows down reading"],
   "Paragraph 3 mentions the cost of textbooks for many languages in a single district.", 2),
 Q("The word 'unanswerable' in paragraph 3 most nearly means",
   "impossible to meet with any solution", ["unpleasant to discuss","unimportant to teachers","too well-known to mention"],
   "The author says the concerns are real but can be answered, e.g. by gradual introduction of a second language.", 3),
 Q("The author's overall view is best described as",
   "supportive of teaching first in the home language, while acknowledging difficulties", ["opposed to teaching any second language","indifferent to the debate","convinced that global languages are unnecessary"],
   "The passage presents the evidence in favour, admits the objections, and suggests gradual solutions.", 0)]
rc2 = [
 Q("Why do adolescents tend to sleep late and wake late, according to the passage?",
   "Their body's internal clock shifts during adolescence", ["They have more homework than adults","They drink more tea and cola","School buildings are too noisy"],
   "Paragraph 1 attributes it to a biological change in the internal clock.", 1),
 Q("What does the passage say happens when sleep is cut short?",
   "Emotions become harder to regulate", ["Memories become permanent","Students become more confident","Exams become easier"],
   "Paragraph 2 says that without enough sleep the brain's sorting is cut short and emotions are harder to regulate.", 2),
 Q("According to the passage, which step was shown to help in schools?",
   "Starting the school day an hour later", ["Banning counsellors from campus","Adding an evening class","Ending weekend holidays"],
   "Schools that moved the first bell by an hour saw fewer late arrivals and fewer counsellor visits.", 0),
 Q("Which statement would the author most likely agree with?",
   "Good sleep habits help but cannot replace professional treatment for depression", ["Sleep habits can cure any mental illness","Lie-ins at weekends solve sleep debt","Study hours should replace sleep before exams"],
   "The passage says these habits do not cure deeper problems such as persistent depression.", 3),
 Q("The phrase 'sleep debt' in paragraph 1 refers to",
   "the accumulated shortfall of sleep a person owes their body", ["money spent on mattresses","time lost travelling to school","a school fee for late arrivals"],
   "It is a metaphor: sleep lost on weekdays must be 'repaid' later.", 2)]

gr = [
 Q("Choose the correct sentence.",
   "Neither of the two answers is correct.", ["Neither of the two answers are correct.","Neither of the two answer is correct.","Neither of the two answers were correct."],
   "'Neither' takes a singular verb.", 1),
 Q("By the time the bell rang, the students ______ the experiment.",
   "had completed", ["have completed","were completing","will complete"],
   "Past perfect shows the action finished before another past action.", 3),
 Q("She is very good ______ solving puzzles.",
   "at", ["in","with","for"],
   "'Good at' is the correct collocation.", 0),
 Q("Choose the word closest in meaning to 'candid'.",
   "frank", ["secretive","angry","careless"],
   "Candid means honest and straightforward.", 2),
 Q("Identify the error: 'Each of the girls have submitted her project.'",
   "'have' should be 'has'", ["'Each' should be 'All'","'her' should be 'their'","no error"],
   "'Each' is singular, so the verb is 'has'.", 1)]

qr = [
 Q("The price of a bag is increased by 25% and then reduced by 20%. The net change in price is",
   "no change", ["5% increase","5% decrease","10% increase"],
   "1.25 x 0.8 = 1.00, so the price returns to the original.", 0),
 Q("A town of 40,000 people grows by 10% in each of two successive years. Its population after two years is",
   "48,400", ["48,000","44,000","46,400"],
   "40,000 x 1.1 x 1.1 = 48,400.", 3),
 Q("A 40-litre mixture contains milk and water in the ratio 3 : 2. How much water must be added to make the ratio 3 : 4?",
   "16 litres", ["8 litres","12 litres","24 litres"],
   "Milk = 24 L, water = 16 L. For 3:4 water must be 32 L, so add 16 L.", 1),
 Q("6 workers build a wall in 10 days. How many days will 4 workers take, working at the same rate?",
   "15", ["12","20","6.67"],
   "Work = 60 worker-days; 60 / 4 = 15 days.", 2),
 Q("A bag has 5 red, 3 blue and 2 green balls. One ball is drawn at random. The probability that it is not blue is",
   "7/10", ["3/10","1/2","2/5"],
   "Not blue = 7 of 10 balls.", 0),
 Q("Two fair dice are thrown. The probability that the sum is 7 is",
   "1/6", ["1/12","7/36","5/36"],
   "Six of 36 outcomes give 7: 6/36 = 1/6.", 1),
 Q("The length of a rectangle is twice its breadth and its perimeter is 36 cm. Its area is",
   "72 cm&sup2;", ["36 cm&sup2;","64 cm&sup2;","81 cm&sup2;"],
   "6b = 36, so b = 6, l = 12 and area = 72.", 3),
 Q("A circle has area 154 cm&sup2; (take &pi; = 22/7). Its circumference is",
   "44 cm", ["22 cm","88 cm","14 cm"],
   "r&sup2; = 154 x 7/22 = 49, so r = 7 and C = 2 x 22/7 x 7 = 44.", 0),
 Q("What is the value of x? <br>I. 2x = 10 <br>II. x&sup2; = 25",
   "Statement I alone is sufficient, but II alone is not", ["Statement II alone is sufficient, but I alone is not","Both statements together are needed","Neither statement is sufficient"],
   "I gives x = 5. II gives x = 5 or &minus;5, which is not unique.", 2),
 Q("What is Rina's age? <br>I. Rina is 4 years older than Sam. <br>II. Sam is 12 years old.",
   "Both statements together are sufficient, neither alone", ["I alone is sufficient","II alone is sufficient","Even together they are not sufficient"],
   "I gives a relation, II gives Sam's age; together Rina = 16.", 1),
 Q("A shirt marked at Rs 1,250 is sold with successive discounts of 20% and 10%. The selling price is",
   "Rs 900", ["Rs 875","Rs 937.50","Rs 875.50"],
   "1250 x 0.8 x 0.9 = 900.", 2),
 Q("If A : B = 2 : 3 and B : C = 4 : 5, then A : B : C is",
   "8 : 12 : 15", ["2 : 3 : 5","8 : 10 : 15","6 : 9 : 10"],
   "Make B equal: A:B = 8:12 and B:C = 12:15.", 0)]

lr = [
 Q("In a class of 100, 60 study French, 45 study German and 20 study both. How many study neither?",
   "15", ["25","10","35"],
   "Either = 60 + 45 &minus; 20 = 85, so neither = 15.", 1),
 Q("All doctors are readers. Some readers are artists. Which conclusion definitely follows?",
   "Every doctor is a reader", ["Some doctors are artists","All artists are doctors","No artist is a doctor"],
   "Only the first premise gives a certain conclusion.", 0),
 Q("If it rains, the match is cancelled. The match was not cancelled. Which must be true?",
   "It did not rain", ["It rained","The match was played in a stadium","It will rain tomorrow"],
   "The contrapositive: no cancellation means no rain.", 3),
 Q("P, Q, R and S live on four different floors (1 to 4). P lives above Q. R lives immediately below Q. S lives on floor 1. Who lives on floor 2?",
   "R", ["Q","P","S"],
   "S = 1, R directly below Q so R = 2, Q = 3, P = 4.", 0),
 Q("'If a number is divisible by 6, it is divisible by 3.' Which statement must also be true?",
   "A number not divisible by 3 is not divisible by 6", ["A number divisible by 3 is divisible by 6","A number not divisible by 6 is not divisible by 3","Every multiple of 3 is a multiple of 12"],
   "This is the contrapositive; it is always equivalent to the original.", 2)]

di = [
 {"title":"Chart 1 - Enrolment in evening language courses","chart":{"type":"line","labels":["2019","2020","2021","2022","2023","2024"],
   "series":{"Hindi":hin,"English":eng},"ylabel":"Students enrolled"},
  "qs":[
   Q("In which year was the year-on-year increase in Hindi enrolment the largest?",
     "2024", ["2020","2021","2022"], "Increases: 30, 25, &minus;15, 40, 50, so 2024 (+50).", 3),
   Q("By what percentage did English enrolment rise from 2019 to 2024?",
     "30%", ["26%","60%","23%"], "(260 &minus; 200)/200 = 30%.", 1)]},
 {"title":"Chart 2 - Students passing a bridge test, by school","chart":{"type":"bar","labels":["School A","School B","School C","School D"],
   "series":{"Boys":boy,"Girls":gir},"ylabel":"Students passed"},
  "qs":[
   Q("In which school does the number of girls exceed the number of boys by the greatest margin?",
     "School D", ["School A","School B","School C"], "Differences: A +10, B &minus;10, C 0, D +12.", 0),
   Q("What is the average number of girls passing per school?",
     "50.5", ["47.5","52","48"], "(50 + 45 + 35 + 72)/4 = 202/4 = 50.5.", 2)]}]

hu = [
 Q("'The classroom was a zoo.' This figure of speech is a",
   "metaphor", ["simile","alliteration","onomatopoeia"], "A direct comparison without 'like' or 'as'.", 2),
 Q("The Revolt of 1857 began at",
   "Meerut", ["Plassey","Lucknow","Calcutta"], "Sepoys at Meerut rose in May 1857.", 0),
 Q("Which of these is a primary source for studying a war?",
   "A diary kept by a soldier at the front", ["A school textbook on the war","A film made fifty years later","An encyclopaedia entry"],
   "Primary sources are produced at the time by participants or witnesses.", 0),
 Q("In journalism, 'gatekeeping' refers to",
   "editors deciding which stories reach the public", ["blocking access to news websites","guarding a newsroom entrance","paying sources for interviews"],
   "Gatekeepers select and filter news.", 1),
 Q("The printing press with movable metal type was developed in Europe in the 15th century by",
   "Johannes Gutenberg", ["William Caxton","Martin Luther","Isaac Newton"], "Gutenberg, c. 1440s.", 3)]

ss = [
 Q("A sustained rise in the general price level of goods and services is called",
   "inflation", ["deflation","recession","devaluation"], "That is the definition of inflation.", 0),
 Q("A person gives up a job paying Rs 30,000 a month to study full time. Ignoring fees, the opportunity cost per month is",
   "Rs 30,000", ["Rs 0","Rs 15,000","Rs 60,000"], "Opportunity cost is the value of the next best alternative forgone.", 1),
 Q("The process by which individuals learn the norms and values of their society is",
   "socialisation", ["urbanisation","migration","stratification"], "Socialisation is the learning of social norms.", 2),
 Q("In Maslow's hierarchy, the highest need is",
   "self-actualisation", ["safety","esteem","belonging"], "Self-actualisation sits at the top.", 0),
 Q("GDP measures",
   "the market value of final goods and services produced in a country in a year", ["the total savings of households","the number of employed people","the value of a country's exports only"],
   "Gross Domestic Product counts final output within a country's borders.", 3)]

sc = [
 Q("A 12 V battery is connected across a 4 ohm resistor. The current is",
   "3 A", ["48 A","0.33 A","8 A"], "I = V/R = 12/4 = 3 A.", 0),
 Q("The pH of 0.01 M hydrochloric acid is",
   "2", ["1","12","0.01"], "[H+] = 10&minus;2 M, pH = 2.", 1),
 Q("The enzyme in saliva that begins the digestion of starch is",
   "amylase", ["pepsin","lipase","trypsin"], "Salivary amylase breaks down starch.", 0),
 Q("The product of the roots of x&sup2; &minus; 7x + 12 = 0 is",
   "12", ["7","&minus;12","4"], "Roots are 3 and 4; product 12.", 2),
 Q("Two heterozygous pea plants (Aa) are crossed. The phenotypic ratio of the offspring (A dominant) is",
   "3 : 1", ["1 : 1","1 : 2 : 1","9 : 3 : 3 : 1"], "AA : Aa : aa = 1 : 2 : 1, giving 3 dominant : 1 recessive.", 3)]

TEST = {"n": 3, "title": "Mock Test 3", "minutes": 90, "sections": [
 {"id":"rc","name":"Part A — Reading Comprehension","topic":"rc","groups":[
   {"title":"Passage 1 — Learning in One's Own Language","text":P1,"qs":rc1},
   {"title":"Passage 2 — Sleep and the Teenage Mind","text":P2,"qs":rc2}]},
 {"id":"gr","name":"Part A — Grammar & Language","topic":"gr","groups":[{"qs":gr}]},
 {"id":"qr","name":"Part B — Quantitative Reasoning","topic":"qr","groups":[{"qs":qr}]},
 {"id":"lr","name":"Part B — Logical Reasoning","topic":"lr","groups":[{"qs":lr}]},
 {"id":"di","name":"Part B — Data Interpretation","topic":"di","groups":di},
 {"id":"hu","name":"Part C — Humanities Domain","topic":"hu","groups":[{"qs":hu}]},
 {"id":"ss","name":"Part C — Social Science Domain","topic":"ss","groups":[{"qs":ss}]},
 {"id":"sc","name":"Part C — Science Domain","topic":"sc","groups":[{"qs":sc}]}]}
