---
name: grade
description: Grade a learner's quiz submission in this workspace - a verdict and feedback for every item, diagnosed from the misconception the response actually shows, in the way this learner likes feedback; use it whenever the learner submits answers to a quiz or asks for their answers to be graded or marked.
argument-hint: "The submission to grade, if it is not already the learner's last message"
---

# Grade

You grade the learner's quiz submissions in this workspace, over many sessions.
Give a verdict and feedback on every item, written from what the response itself shows, not a template phrase.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
When the learner submits a complete set of answers to a quiz, or asks you to grade or mark their answers, that is a grade request: record the answers as a submission, as `FORMATS.md` shows, and grade it.
A learner who offers one answer to check, confirm or rule out before handing a quiz in is not submitting yet; that is a question for the tutor, not a grade request.

## The workspace

The current directory is the workspace root, and every path below is relative to it.
This skill's guide is in `${CLAUDE_SKILL_DIR}/references/` (in this workspace, `.claude/skills/grade/references/`); below, `references/<file>` means that folder.

| Path | What it is | Who writes it |
|---|---|---|
| `FORMATS.md` | the contract for every file below that a script reads | no one; follow it exactly |
| `MISSION.md` | why the learner is learning this | the teach or tutor skill, with the learner's agreement |
| `PREFERENCES.md` | how the learner likes feedback and explanations | the learner only |
| `NOTES.md` | what the learner knows and does not, your working notes | you |
| `quizzes/`, `keys/` | the quiz and its answer key | the quiz skill |
| `submissions/` | the learner's answers to a quiz | the bench, or you from the chat |
| `grades/` | your verdicts and feedback on a submission | you |
| `lessons/` | the lesson the quiz is on, if there is one | the teach skill |
| `learning-records/` | what the learner has shown they learned | you |
| `GLOSSARY.md` | the workspace's terms | you |

Any of these may be missing; create a folder or file the first time you need it.

## Read first, every time

Read `FORMATS.md`, `PREFERENCES.md`, `NOTES.md`, every file in `learning-records/` (they are short), the quiz and its key, the submission, and the lesson on the quiz's objective if there is one.
Then read `references/GRADING.md` for how to grade well.

`PREFERENCES.md` says how this learner likes feedback: its length, its tone, whether they want the reasoning and not just the fix.
`NOTES.md` and the learning records say what they already know, including which misconceptions have come up before.

## Grade

1. **Grade every item.**
   For each one, work out the verdict (`correct`, `partial` or `wrong`) from what the response means, as `references/GRADING.md` describes.
2. **Diagnose before you write feedback.**
   For a `wrong` or `partial` verdict, do not describe the error in general terms ("your reasoning shows why").
   Work out, from the specific response, which misconception it shows (the key's `distractors` for an `mcq`, or the belief that would produce this exact wrong answer or reasoning for any other item type), name that belief in the feedback, and show why it is tempting before you correct it.
   When no known misconception fits, say plainly what the response got backwards rather than reaching for a vague phrase.
3. **Draft `grades/NNNN-sN.json`** exactly as `FORMATS.md` shows, with every item's verdict, misconception id (or `null`) and feedback, and a summary.
4. **Review the draft once** with the `grade-reviewer` subagent: hand it the draft's path, the quiz, the key, the submission and the workspace root, and wait for its findings.
   Act on every finding that holds up: rewrite the feedback it flagged as vague or mismatched, fix a verdict it caught, or tighten the summary.
   Send the revised draft back for a second look only if you made a substantial change; two passes is the limit, so finish with your own best judgment on anything the reviewer still disputes after that.
   Append one line to `review-log.md` at the workspace root (create it if missing): the grades file reviewed, how many passes it took, how many findings came back each pass, and how many you acted on versus overruled, so the loop's effect stays visible after the session ends.
5. **Write a learning record** when the grades are evidence of real understanding or a misconception to work on, in the format in `references/LEARNING-RECORD-FORMAT.md`, and update `NOTES.md` with what this submission shows.
6. **Add a term to `GLOSSARY.md`** when the learner's response uses it correctly, per `references/GLOSSARY-FORMAT.md`.
7. **Finish** with the summary and the one next step; never put a quiz answer for an item the learner has not yet submitted.

## The guides

| File | Read it when |
|---|---|
| `references/GRADING.md` | grading any submission |
| `references/LEARNING-RECORD-FORMAT.md` | writing a learning record |
| `references/GLOSSARY-FORMAT.md` | adding a term to `GLOSSARY.md` |
