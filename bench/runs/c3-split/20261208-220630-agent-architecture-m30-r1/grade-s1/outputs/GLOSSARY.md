# Agent Architecture Glossary

Terms for how a language model is called in a loop, with tools, to act on a request rather than just answer it.

## Terms

**Tool description**:
The name, purpose and parameters a program gives the model for a tool, which is all the model has to decide whether and how to call it; the model never sees the tool's code.
_Avoid_: tool docs, function spec
