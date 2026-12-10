# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

The skill change that mattered the most was the grade skill. Before feedback like "Wrong, and your reasoning shows why" told the learner nothing about what was actually wrong but after making the change, grading started naming the specific misconception. This occured in round 1 of reviews/c1-skills.md and after the change the useful, explains enough, and personalized all scored a 5 on the rating. 

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The lesson-reviewer caught 5 figure-overflow findings in one pass. The quiz-reviewer caught q3 and q5 contradicting each other across two passes, plus caught its own near-leak. The grade-reviewer's clearest catch was grade-s2 being graded against the wrong learner's submission entirely. For cost teach went from 9.1 to 16.1 minutes, quiz from 2.3 to 12.3 minutes, grade from 3.8 to 9.9 minutes. Based on these results the one that does not feel needed is the grade reviewer. 

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.


The lesson ratings barely moved between c2-review and c3-split, only Pedagogy ticked up (4→5), Technical correctness, Alignment, and Overall quality all stayed flat at what they already were. Cost-wise, teach itself went from 16.1 to 17.7 minutes, and total subagents more than doubled across the whole run (6 to 13), though oddly the total list-price actually went down slightly (9.51 to 7.50). Based on these results I do not think it was worth the price. 

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

All of the skills and subagents except the review skill made it into the final config. The reason that I dropped review was because a component only stays if it measurably improved a rating or a check without a cost increase that outweighed it. The teach split barely moved between c2-review and c3-split, only Pedagogy ticked up (4→5), Technical correctness, Alignment, and Overall quality all stayed flat at what they already were. Cost-wise, teach itself went from 16.1 to 17.7 minutes, and total subagents more than doubled across the whole run (6 to 13), though oddly the total list-price actually went down slightly (9.51 to 7.50). Based on these results I do not think it was worth the price. 

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I removed the lesson-reviewer in the ablation run and I predicted that the cost was not worth the benefit. Removing the lesson-reviewer did not hurt the quaility and may have helped it because teach facts 1.00 vs final's mean 0.83, behavior met 0.17 vs 0.11, while costing less overall (9.29M tokens, $10.17 vs final's 11.87M tokens, $10.83).

Final-minus-lesson-reviewer is only 1 run against final's 3, and final's own range already spans 0.67 to 1.00 on teach facts, so a single ablation run falling at 1.00 could just be normal variation. One run tells us it's plausible the reviewer isn't paying for itself here, but not that it's proven, since we have not run the ablation enough times to rule out noise.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

The blind tally for each job is:
    Teach: 1-1-1 tie.
    Quiz: c0-baseline 0, final 2, 1 tie.
    Grade: c0-baseline 21, final 15.
    Tutor: c0-baseline 5, final 13.
All of the results agreed with my open reviews except for the quiz job. I think that this happened because there is the least room for variation and mistakes in the quiz. 

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

On my test topic the baseline did better. Teach facts 0.67 (c0-baseline) vs 0.33 (final), behavior met 0.40 vs 0.20, both favoring c0-baseline, the opposite of the shared topic where final scored higher ratings across the board in my major review. 

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

For the stretch I did the length studies. At 10 minutes, c1-skills actually did better (0.89 vs final's 0.75), but at 60 minutes final pulled ahead (0.92 vs c1-skills's 0.83). So c1-skills's score drifted down slightly as length grew (-0.06) while final's went up (+0.17), a combined gap of about 0.23, which clears the Δ=0.2 threshold, and in the direction I predicted (c1-skills loses more as length grows).
