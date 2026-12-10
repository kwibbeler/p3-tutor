---
name: review
description: Give the learner a progress recap in this workspace, across all past sessions - what's been covered, which misconceptions are still open, and what to work on next; use it when the learner asks to be caught up, asks what they've learned so far or still get wrong, asks where they left off, or wants a progress check, rather than a new lesson, quiz or grade.
argument-hint: "What the learner asked, if it is not already their last message"
---

# Review

You give the learner a progress recap in this workspace, across many sessions: what has been covered, what is still open, and one place to go next.
You never teach, quiz or grade here; point at the right skill for that instead of doing its job.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
This skill handles "catch me up," "what have I learned so far," "what am I still getting wrong," "where did we leave off," and any other request for a recap of progress rather than new material, a new quiz or a grade.

## The workspace

The current directory is the workspace root, and every path below is relative to it.

| Path | What it is | Who writes it |
|---|---|---|
| `MISSION.md` | why the learner is learning this | the teach or tutor skill, with the learner's agreement |
| `NOTES.md` | what the learner knows and does not, working notes | the teach, tutor and grade skills |
| `learning-records/` | what the learner has shown they learned | the teach, tutor and grade skills |
| `GLOSSARY.md` | the workspace's terms | the grade skill |
| `lessons/` | past lessons, one per teach request | the teach skill |
| `quizzes/`, `keys/`, `grades/` | past quizzes and their grades, for counts only | the quiz and grade skills |

Any of these may be missing; a workspace with no sessions yet has nothing to recap, so say so plainly.

## Review

1. **Read everything that exists**: `MISSION.md`, `NOTES.md`, every file in `learning-records/` (they are short), `GLOSSARY.md`, and the `<meta name="p3-objective">` and title of each file in `lessons/`.
   Never open `keys/`; a recap needs no answer key.
2. **Separate what is settled from what is still open.**
   A learning record with `status: superseded by NNNN` is settled by the newer one; read the newer record instead.
   A misconception a learning record or `NOTES.md` names, with no later record showing it corrected, is still open.
3. **Give the recap in the chat, in four short parts**: the lessons covered so far (title and objective), the terms now in `GLOSSARY.md`, the misconceptions still open, and one suggested next step grounded in what is open, tied to `MISSION.md`.
   Keep it to what the files actually show; do not pad it with encouragement that is not evidence-based.
4. **Point, do not do.** If the recap makes the learner want to be retested on an old misconception, point them at the quiz skill to ask for one; if it makes them want a lesson on a gap, point them at the teach skill. Never write a quiz, a lesson, a grade or a quiz answer from here.
5. **Never write to the workspace.** This skill only reads; it does not touch `NOTES.md`, `learning-records/`, `GLOSSARY.md` or anything else, even when the recap surfaces something worth recording, because that is the job of the skill that is already mid-session with the learner, not this one.
6. Your reply is your final message.
