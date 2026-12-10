# The belief that the model executes tools itself has not been corrected

On quiz 0001, Riley gave the same reasoning on both attempts, four days apart: s1 said the model "runs the 3 tools itself," and s2 (spaced practice, from memory) still wrote "the model can only run one tool itself each time it's called," even though s2's final numeric answer (4) was correct. This is the exact gap flagged as unchecked in learning record 0002: Riley has not yet distinguished the model *requesting* a tool from the program *executing* it, and the belief survived unprompted across two independent attempts rather than being a one-off slip.

**Evidence:** Quiz 0001, q4. s1 ("it runs the 3 tools itself and answers") and s2 ("the model can only run one tool itself each time it's called"), submissions/s1.json and submissions/s2.json, graded in grades/0001-s2.json as misconception M4.

**Implications:** This should be corrected explicitly before moving on to context and memory, since that topic depends on the same model/program boundary (the model only ever sees what is handed back to it as text; it never runs anything). Teaching context/memory on top of this gap risks the model being pictured as reaching out and acting, rather than only producing the next request.
