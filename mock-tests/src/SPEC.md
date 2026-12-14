# Mock test data format (Azim Premji UG Entrance mock tests)

Write `mock-tests/src/mock_N.py` defining one dict `TEST`. Pure Python, no imports needed except optional stdlib.

```python
TEST = {
 "n": 1, "title": "Mock Test 1", "minutes": 90,
 "sections": [
  {"id":"rc","name":"Part A — Reading Comprehension","topic":"rc","groups":[
     {"title":"Passage 1 — <title>", "text":"<p>…</p><p>…</p>",   # original passage, 250-350 words, HTML paragraphs
      "qs":[ Q, Q, Q, Q, Q ]},
     {"title":"Passage 2 — …", "text":"…", "qs":[ 5 Qs ]} ]},
  {"id":"gr","name":"Part A — Grammar & Language","topic":"gr","groups":[{"qs":[5 Qs]}]},
  {"id":"qr","name":"Part B — Quantitative Reasoning","topic":"qr","groups":[{"qs":[12 Qs]}]},
  {"id":"lr","name":"Part B — Logical Reasoning","topic":"lr","groups":[{"qs":[5 Qs]}]},
  {"id":"di","name":"Part B — Data Interpretation","topic":"di","groups":[
     {"title":"Chart 1 — …","chart":CHART,"qs":[2 Qs]}, {"title":"Table/Chart 2 — …","chart":CHART,"qs":[2 Qs]} ]},
  {"id":"hu","name":"Part C — Humanities Domain","topic":"hu","groups":[{"qs":[5 Qs]}]},
  {"id":"ss","name":"Part C — Social Science Domain","topic":"ss","groups":[{"qs":[5 Qs]}]},
  {"id":"sc","name":"Part C — Science Domain","topic":"sc","groups":[{"qs":[5 Qs]}]},
 ]}
Q     = {"q":"question text (HTML allowed, use &lt; for <)", "opts":["A","B","C","D"], "ans":2, "exp":"1-3 sentence worked solution / reasoning"}
CHART = {"type":"bar","labels":["Jan","Feb"],"series":{"Boys":[10,20],"Girls":[12,18]},"ylabel":"Students"}   # grouped bar
      | {"type":"line","labels":[...],"series":{...},"ylabel":"..."}
      | {"type":"pie","labels":[...],"values":[...]}          # values are percentages or counts
      | {"type":"table","header":["Year","Sales"],"rows":[["2020","40"],["2021","55"]]}
```
Total 51 questions, 1 mark each (domain sections: student answers only their own domain; 15 shown).
ans is the 0-based index of the correct option; vary it (roughly uniform over 0-3). Exactly 4 options.
