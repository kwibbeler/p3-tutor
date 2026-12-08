# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261208-182150-agent-architecture-m30-r1

**My thoughts:**

This new run did a great job of incorporating the feedback that I gave about how the self check short answer questions should be structured.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/practice-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Your c2-review major review asked for the lesson's self-check questions to have a real text box the learner answers before seeing feedback, instead of a reveal-only link, so a practice-writer subagent writes each warm-up and comprehension check as a self-contained input-and-Check-button block that only shows feedback after the learner submits; your Round 1 thoughts confirm the structure came out the way you asked for.

### Round 2

**Run:** bench/runs/_live/20261208-195716-agent-architecture-m30-r1

**My thoughts:**

The addition of the diagram showing where the current lesson fits into the overall plan in a neat way. 

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/course-mapper.md, tutor/.claude/skills/teach/SKILL.md
- Why: You asked for a short diagram showing where the current lesson fits into the whole course, so a course-mapper subagent reads the earlier lessons' titles and objective ids plus the mission and draws a "you are here" sequence near the lesson's opening; your Round 2 thoughts confirm it came out neat.

## Major review

**Run:** bench/runs/c3-split/20261208-220630-agent-architecture-m30-r1

**Live tries:**

Looking at the new lessons, quizzes and tutor options I notice that by spawning the subagents to split up the teach job it does seem to improve the overall quality and organization of the lesson. It seems like because each agent can focus on a smaller task then it becomes an expert at just that one thing. 

### Lesson

#### Technical correctness and facts

Rating: 5

The content is correct based on my judgement. 

#### Pedagogy

Rating: 5

The flow of the lesson and the self check questions is ideal. 

#### Alignment with the learning goal

Rating: 5

The content stays on topic of the learning goal. 

#### Overall quality

Rating: 5

This is by far the best overall quality of all the runs and iterations thus far. 

### Compared with the previous step

The diagrams have been improved upon even more and the map showing where the current lesson fits into the course is a great addition.

### What the next step should fix

I don't have any feedback content wise on what the next steps should fix so I think trying to get similar results but using less tokens to minimize cost could be a good approach. 
