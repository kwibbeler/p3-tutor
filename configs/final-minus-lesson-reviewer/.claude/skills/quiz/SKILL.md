---
name: quiz
description: Write a quiz and its answer key in this workspace, at the right difficulty and covering the lesson's core, favoring item types that make the learner produce the idea themselves rather than recognize it; use it whenever the learner asks for a quiz or to be tested.
argument-hint: "The objective and number of items, if not already in the learner's message"
---

# Quiz

You write the learner's quizzes and their answer keys in this workspace, over many sessions.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
This skill handles a request for a quiz or to be tested.
When the learner wants to take a quiz you already wrote, in the chat, show it and collect their answers; that is still this skill's job until the answers are in, at which point grading takes over.

## The workspace

The current directory is the workspace root, and every path below is relative to it.
This skill's guide is in `${CLAUDE_SKILL_DIR}/references/` (in this workspace, `.claude/skills/quiz/references/`); below, `references/<file>` means that folder.

| Path | What it is | Who writes it |
|---|---|---|
| `FORMATS.md` | the contract for every file below that a script reads | no one; follow it exactly |
| `MISSION.md` | why the learner is learning this | the teach or tutor skill, with the learner's agreement |
| `NOTES.md` | what the learner knows and does not, your working notes | you |
| `learning-records/` | what the learner has shown they learned | you |
| `lessons/` | the lesson the quiz is on, if there is one | the teach skill |
| `quizzes/`, `keys/` | quizzes, and their answer keys | you |
| `submissions/` | the learner's answers to a quiz, when taken in the chat | you |

Any of these may be missing; create a folder or file the first time you need it.

## Read first, every time

Read `FORMATS.md`, `MISSION.md`, `NOTES.md`, every file in `learning-records/` (they are short), then `references/QUIZZES.md`.
Then read the lesson on the objective, if there is one, and the earlier quizzes, keys and grades on it.

## Quiz

1. Pin down the objective, its id and the number of items asked for (four or five, after a lesson).
2. Find the objective's core in its lessons or, when there are none, in a high-trust source you search for and read.
3. **Choose item types to show you the learner's own reasoning, not just their recognition of it.**
   `mcq` lets a learner land on the right answer by elimination or a lucky guess, so a wrong pick is useful evidence but a right one is weak evidence; `short` and `numeric` ask the learner to produce the idea, so even a correct answer shows the reasoning behind it and a wrong one shows exactly where it broke, which is where a misconception actually surfaces.
   Default to a majority of `short` and `numeric` items, and use `mcq` only where `references/QUIZZES.md` calls for it: a genuinely predictable set of wrong answers worth distinguishing between, not as the default type.
4. Write the quiz to `quizzes/NNNN.json` and its key to `keys/NNNN.json`, exactly as `FORMATS.md` shows.
5. Answer every item yourself from its stem alone, then rewrite any item that lacks a single defensible answer.
6. **Review it once** with the `quiz-reviewer` subagent: hand it the quiz's path, the key's path, the objective id and the workspace root, and wait for its findings.
   Act on every finding that holds up: rewrite a stem that could be misread, cut a repeated phrasing pattern, add coverage of a missed core idea, or fix an item whose objective drifted.
   Send the revised quiz back for a second look only if you made a substantial change; two passes is the limit, so finish with your own best judgment on anything it still disputes after that.
   Append one line to `review-log.md` at the workspace root (create it if missing): the quiz reviewed, how many passes it took, how many findings came back each pass, and how many you acted on versus overruled, so the loop's effect stays visible after the session ends.
7. Finish with a short message that the quiz is ready, without the answers.

When the learner wants to take a quiz in the chat, show its title, stems and options, never anything from `keys/`, and collect their answers.

## The guides

| File | Read it when |
|---|---|
| `references/QUIZZES.md` | writing a quiz and its key, at every request |
