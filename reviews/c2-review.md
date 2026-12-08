# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261208-021522-agent-architecture-m30-r1

**My thoughts:**

Looking at the graded feedback for round 1 I notice that even when the answer is correct, we still provide an explanation so the user can confirm thier thinking. This is the statement I like: "Correct. What makes it an agent is the loop itself: the model picks an action, the program carries it out, and the result comes back for the next step, until something stops it. A bigger model or a longer prompt only changes what one call can do, not the structure of the system."

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Your Round 1 thoughts had nothing to fix in grading, so the change that most answers where the project stands is the next review loop the plan calls for; your c1-skills major review rated the lesson 1 on overall quality (messy diagrams), 2 on writing quality and 3 on pedagogy, so a lesson reviewer checks for the missing "why", reveal-only practice with no real attempt first, a stated objective, and figures whose text looks likely to overflow its box, before teach finishes a lesson.

### Round 2

**Run:** bench/runs/_live/20261208-022951-agent-architecture-m30-r1

**My thoughts:**

The diagrams are much more inproved and the text is now in the text boxes and neater as I requested. 

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: Your Round 2 thoughts confirmed the diagram fix and had nothing new to address, so this change moves on to the third review loop the plan calls for; your c1-skills major review rated the quiz's writing quality at 2, sounding repetitive and generic, so a quiz reviewer checks for repeated phrasing across stems and a rationale that actually earns its place, alongside difficulty, coverage, wording and alignment, before quiz finishes a draft.

### Round 3

**Run:** bench/runs/_live/(bench/runs/_live/20261208-025537-agent-architecture-m30-r1

**My thoughts:**

The content is more concise and does not run on anymore.

**What changed:**

- Kind: other
- Files: tutor/.claude/skills/grade/SKILL.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/quiz/SKILL.md
- Why: Your last three rounds confirmed each loop's fix rather than flagging a new problem, so instead of a fourth reviewer this change answers advice from the step's own guide that none of the loops had yet: each skill now appends a line to `review-log.md` after its review pass, recording how many passes it took and how many findings it acted on versus overruled, so what a loop actually did stays visible once the session ends, which your major review and the component inventory's with-and-without entries can both point to.

## Major review

**Run:** bench/runs/c2-review/20261208-032036-agent-architecture-m30-r1

**Live tries:**

The tutor does a good job of understanding the users request and directly answering the question using the preferences. 

### Lesson

#### Technical correctness and facts

Rating: 5

Lesson and quiz and tutor content is factual and cites sources when applicable. 

#### Pedagogy

Rating: 4

The diagrams and overall organization of the lesson is what I would expect and up to my standards. 

#### Alignment with the learning goal

Rating: 4

Again sometimes the learning goal is a little unclear but things are overall alligned. 

#### Overall quality

Rating: 5

Very neat and professional overall. 

### Quiz

#### Difficulty

Rating: 5

I would say the quiz difficulty is what is desired and expected for this content. 

#### Coverage of the lesson's core

Rating: 5

Stays on topic and does not ramble on unnecessarily. 

#### Wording and possible misreadings

Rating: 5

I don't see and wording or misreading issues.

#### Writing quality

Rating: 5

Professional and inviting. 

#### Alignment with the learning goal

Rating: 5

Stays on topic and explains content in an approachable way. 

### Feedback

#### Useful

Rating: 5

Feedback does a good job of pinpointing where the misunderstanding occured. 

#### Explains enough

Rating: 5

Yes gives context and a reason but does not ramble on. 

#### Personalized to how I like things explained

Rating: 5

Very focused on my preferences. 

### Compared with the previous step

Compared with the previous step this version does a much better job making the diagrams more readable and visually appealing. I also think the the lesson content is less repetitive and the "AI slop" feel is gone too.

### What the next step should fix

My one suggestion for the next step would be to have the short answer questions in the lesson be interactive so actually have a text box where the user can write there response before they check their answer. 
