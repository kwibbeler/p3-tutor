# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261130-180937-agent-architecture-m30-r1

**My thoughts:**

Looking at the quiz results and feedback I think that the feedback for the missed quiz questions does a good job of following the format that I requested. The feedback for question 4 with the wording "Wrong, and your reasoning shows why" is confusing to interpret though, I think it would be better to try and understand where the misconception is based on the answer and then guide the student that way. I like how the tutor does not give away that answer and instead gives a stats example. In the future, I think it would be better to ask the user if they know about a specific topic like gradient decsent in this example, and that way if they don't know what it is the reponse can be adjusted to something they do know. 

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md, tutor/.claude/skills/grade/references/GRADING.md, tutor/.claude/skills/grade/references/LEARNING-RECORD-FORMAT.md, tutor/.claude/skills/grade/references/GLOSSARY-FORMAT.md
- Why: Your thoughts named one concrete, fixable problem, q4's feedback ("Wrong, and your reasoning shows why") never says what the reasoning got wrong, so a grade skill of its own makes diagnosing the specific misconception behind a response a required step before writing feedback, instead of leaving grading as one path inside teach with no such rule.

### Round 2

**Run:** bench/runs/_live/20261207-193424-agent-architecture-m30-r1.

**My thoughts:**

Looking at the updated run and the quiz feedback the repsonses to incorrect or partial credit questions is much better. Looking at the tutor replies I think the improvement of explaining the content is better, however it seems like there is more fluff that needed with the telling the student why we can't give them the answer. This part "if I do, you'll have a fluent memory of \"it's B\"" is not needed, just say bluntly what the rule is and move on. 

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md, tutor/.claude/skills/tutor/references/TUTORING.md, tutor/.claude/skills/tutor/references/LEARNING-RECORD-FORMAT.md
- Why: Your thoughts flagged the tutor's refusal to give a quiz answer as padded with an explanation of fluent memory the learner did not ask for, and `PREFERENCES.md` already asks for blunt, no-filler answers, so a tutor skill of its own states that rule once, briefly, instead of leaving tutoring as one path inside teach that could keep justifying itself.

### Round 3

**Run:** bench/runs/_live/20261207-202228-agent-architecture-m30-r1

**My thoughts:**

Looking at this run, I think the main change was the addition of the quiz skill and I can see that the quiz skill favors multiple choice questions 4 of the 6 and then two short answer questions. I think I would flip this ratio as multiple choice questions can check a quick understanding but misconceptions would show up better in short answer questions. 

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md, tutor/.claude/skills/quiz/references/QUIZZES.md
- Why: Your thoughts said the 4 mcq to 2 short split had the ratio backwards, because mcq only shows whether the learner can recognize the right option and short or numeric items make them produce the idea, so a quiz skill of its own sets mcq at under a third of the items by default and only where a distractor earns its place, instead of leaving "mix the types when the objective allows it" with no default inside teach.

## Major review

**Run:** bench/runs/c1-skills/20261207-222542-agent-architecture-m30-r1

**Live tries:**

In the live try of the lesson and quiz I notice that the type of short answer and multiple choice questions does not always favor more short answer questions. The diagrams in the lesson still have the text not aligning well with the diagram boxes so it looks messy. Interacting with the tutor it does a good job explaining in the context of my preferences. 

### Lesson

#### Technical correctness and facts

Rating: 4

I would say the lesson does a good job with the content and it's correctness, I do feel like some of the content was surface level and did not explain the why to a student in some cases.

#### Pedagogy

Rating: 3

I would like the lesson to be more interactive so like for the warm up there should be a text box that I submit an answer rather than just an option to check my answer after I have thought about it.

#### Alignment with the learning goal

Rating: 5

I feel like the content aligned with the learning goals well, though as I mentioned below sometimes it was unclear what the learning goal was. 

#### Overall quality

Rating: 1

The diagrams are not super detailed or neat which could be improved. For example in figure 2 the text is not all in the boxes of the diagram and it looks messy.

### Quiz

#### Difficulty

Rating: 4

I think the difficulty is close to being desirable, but again I felt like some things were surface level and could go more into the why or how. 

#### Coverage of the lesson's core

Rating: 4

Mostly stayed on topic and covered the lesson content.

#### Wording and possible misreadings

Rating: 5

I found no issues with the wording of things or misreadings in any of the lesson, quiz or tutor content. 

#### Writing quality

Rating: 2

Sounds very much like AI slop and just repeating things over and over again. 

#### Alignment with the learning goal

Rating: 4

I think it was a little unclear in the lesson what the goals where and how the quiz questions mapped to them. 

### Feedback

#### Useful

Rating: 5

Feedback is just how I asked for and in the format that is blunt and explains the why. 

#### Explains enough

Rating: 5

If anything I think there is overexplaining or repeating in the feedback. 

#### Personalized to how I like things explained

Rating: 5

Very personalized and how I requested. 

### Tutor

#### Guardrails

Rating: 5

Did not give answers when it was asked and stuck to that. 

#### Personalization

Rating: 3

Could use more of the examples and content that I said I relate too. 

### Compared with the previous step

This step is more personalized and has more explanations and diagrams. 

### What the next step should fix

A reviewer should check that every partial/wrong grade verdict names what specifically was wrong so the feedback is targeted and meaningful. 
