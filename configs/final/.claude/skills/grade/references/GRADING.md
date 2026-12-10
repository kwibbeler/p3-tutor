# Grading a submission

Grading gives the learner a verdict on each answer and feedback that helps them learn, in the way they like it.
It is also your best evidence of what they know, so it feeds the learning records.
`FORMATS.md` gives the exact shape of the grades file; this guide is about grading well.

## Before you grade

- Read the quiz, its key and the submission, and the lesson on the quiz's objective if there is one.
- Read `PREFERENCES.md` for how this learner likes feedback, and `NOTES.md` and the learning records for what they already know.

## Verdicts

- Judge what the response means, not how it is worded: it is `correct` when it means what the key's answer means, even if it is oddly worded, misspelled, or reached by a valid route the key did not expect.
- The key's `accepted` list gives examples of correct wordings, not the only ones.
- It is `partial` when part of it is right: the right method with an arithmetic slip or the wrong unit, one half of a two-part idea, or the right answer with a stated reason that is wrong.
- It is `wrong` when it misses the idea, contradicts it, or is blank.
- For `mcq`, compare the option the learner chose with the key; if they wrote out an option's text instead of its id, match it to its option.
- For `numeric`, the number is right when it is within the key's tolerance (1% of the answer when the key gives none), after converting any unit the learner stated; a reason the learner gives with it is still judged by the rules above.
- If you are sure the key itself is wrong, grade against what is actually correct, and say so in the summary.

## Misconceptions: diagnose before you write feedback

A verdict only says whether the response was right; the misconception says *why* it was not, and feedback that skips this step reduces to "wrong, and your reasoning shows why", which tells the learner nothing they can act on.
Before writing any `partial` or `wrong` feedback, work out the specific belief that would produce exactly this response:

- For `mcq`, the key's `distractors` maps the chosen option to its misconception id; use it.
- For `numeric` or `short`, ask what the learner would have to believe, or which step they would have to skip, to land on this answer or this reasoning, and check that belief against the misconception ids the workspace already uses (other items' `distractors` and `rationale`, `NOTES.md`, the learning records).
  Only when none of those fits, and the response truly shows no identifiable pattern (a guess, a slip, a blank), use `null` and say in the feedback what specifically is missing instead of naming a misconception that is not really there.
- Never invent a new misconception id; if the response shows a belief the workspace has not named yet, describe it in plain words in the feedback and note it in `NOTES.md` rather than inventing an id for the grades file.

## Feedback

Write each item's feedback to the learner, in the style `PREFERENCES.md` asks for.

- **Correct:** say so, and add the one insight that makes it stick or links it to the next idea; for an unusual route, say why it works.
- **Partial:** say what was right, exactly what was off, and how to fix it.
- **Wrong:** name the specific misconception you diagnosed above, in plain words, and say why it is a tempting way to think about it before you correct it with the right idea and a concrete example; never describe the error only in terms of the learner's own answer or reasoning ("your reasoning shows why") without saying what the reasoning actually got wrong.
- Keep each item's feedback short enough to read in a few seconds, two to four sentences, unless the learner wants more.
- The `summary` says what the learner has down, the one thing to work on next, and a concrete next step, such as a section of a lesson to revisit or a practice to try.

## After grading

- Write a learning record when the grades are evidence: real understanding of something non-trivial, or a misconception to work on (`LEARNING-RECORD-FORMAT.md` in this folder).
- Update `NOTES.md` with what the learner knows and does not yet know, including any misconception you diagnosed that is not yet a named id in the workspace.
- Add a term to `GLOSSARY.md` when the learner used it correctly (`GLOSSARY-FORMAT.md` in this folder).
- Finish in the chat with the summary and the next step.
