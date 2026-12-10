---
status: active
---

# The model requests a tool but still gets described as "running" it

On quiz 0001 (submission s2), Riley picked the correct MCQ answer for q2 - the model's output is a structured request, not the tool running - but one question later, explaining q4 in their own words, described the model as "running" check_calendar, search_manuals and check_training_record itself, one per call. The numeric answer (4 calls) was still right, reached through that belief rather than through counting requests-plus-answer. This is M4, and it survives recognition (picking an option) but resurfaces in production (explaining it from scratch).

**Evidence:** quiz 0001, submission s2, items q2 (correct) and q4 (right number, M4 in the reasoning).

**Implications:** The upcoming context-and-memory lesson leans on the model/program boundary (who sees what, who acts on what); reinforce explicitly that the model only ever asks, never runs, before building on it. Worth a quick explain-it-yourself check before moving on, rather than another MCQ, since MCQ already passed and didn't catch this.
