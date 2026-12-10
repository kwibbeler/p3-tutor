# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Purpose, Review and Kept in final are yours.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### grader

- Kind: subagent
- Step added: final
- Purpose: This subagent exists because of the guard, once final's hook keeps keys/ away from the main conversation, grading can't happen there anymore, so grader is the subagent the guard actually permits to read the key and grade against it.
- With and without: without, bench/runs/c3-split/20261208-220630-agent-architecture-m30-r1 (grading ran in the main conversation); with, reviews/final.md, Round 1
- Review: TODO
- Kept in final: yes

### course-mapper

- Kind: subagent
- Step added: c3-split
- Purpose: The course-mapper works on putting the current lesson in the context of the overall course
- With and without: without, bench/runs/_live/20261208-182150-agent-architecture-m30-r1 (reviews/c3-split.md, Round 1); with, reviews/c3-split.md, Round 2
- Review: The diagram that shows where the current lesson fits in the course was effective. 
- Kept in final: Yes

### practice-writer

- Kind: subagent
- Step added: c3-split
- Purpose: The practice-writer makes the short answer self-check questions interactive so the user can now type there answers in the text box before checking them.
- With and without: without, bench/runs/c2-review/20261208-032036-agent-architecture-m30-r1 (the c2-review major review run); with, reviews/c3-split.md, Round 1
- Review: The updated lesson now has a text box for the short answer self-check questions. 
- Kept in final: Yes

### lesson-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Checks a drafted lesson, before teach finishes it, for the specific things your c1-skills major review rated low: a missing "why," practice that just reveals the answer instead of letting you attempt it first, whether the lesson states its objective plainly, and figures whose text looks likely to overflow its box. 
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: The run's review-log.md shows one pass, five findings, all fixed, with the specific labels named ("call 4: answers," "+ training record," and so on). 
- Kept in final: yes, kept in final, and also the subject of the ablation test to see whether it still earns its cost

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Checks a drafted quiz, before quiz finishes it, for repeated phrasing across stems and a rationale that doesn't earn its place, alongside the standard difficulty, coverage, wording and alignment checks.
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Review: Before, the quiz read repetitive and generic, but with it, two passes caught q3 and q5 teaching opposite lessons from the same pattern, plus the reviewer caught its own rewrite nearly leaking an answer.
- Kept in final: Yes

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: The purpose of this skill is to make sure that the feedback on the quiz questions is meaningful to the student and not misleading. 
- With and without: without, bench/runs/c1-skills/20261207-222542-agent-architecture-m30-r1 (c1-skills major review); with, reviews/c2-review.md, Round 1
- Review: The new feedback with this skill was "You picked (a): the model reading the calendar by opening the booking system itself. That's tempting because the model ends up using that data, but it never touches the booking system — what it outputs is a structured request naming check_calendar with the laser cutter and tomorrow's date as arguments. The program is what runs the call and hands back the result." does a better job of explaining why the user might have chosen the answer they did. 
- Kept in final: Yes

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: Ensure that the diagrams are neat and readable for the user. 
- With and without: reviews/c0-baseline, the shipped teach doing all four jobs (without), against reviews/c1-skills.md's major review run, bench/runs/c1-skills/20261207-222542-agent-architecture-m30-r1 (with), where teach is narrowed to its own job
- Review: The text on the figures is better displayed than before.
- Kept in final: Yes

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: Provide feedback to the user on their quiz answers. 
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with)
- Review: The new skill tries to interpret where the user had a misunderstanding if they got a question incorrect. 
- Kept in final: Yes

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: Orginally the tutor did not give the answer away but it also gave a big long explanation as to why it could not do that.
- With and without: reviews/c1-skills.md, Round 2 (without) and Round 3 (with)
- Review: Now the tutor clearly states its rules but does not spend too much time on it. 
- Kept in final: Yes

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: Change the question type to favor short answer questions. 
- With and without: reviews/c1-skills.md, Round 3 (without) and Round 4 (with)
- Review: The newer quiz had 3 short answer and 2 multiple choice. 
- Kept in final: Yes

### review

- Kind: skill
- Step added: final-review
- With and without: without, bench/runs/final/20261209-005725-agent-architecture-m30-r1 (no component gives a progress recap; teach, tutor, quiz and grade each write new material instead of summarizing past sessions); with, a live `review` try in `tutor/` (log it under Quick rounds in reviews/final.md if you want it recorded there)
- Review: TODO
- Kept in final: no, cost more and did not improve results

