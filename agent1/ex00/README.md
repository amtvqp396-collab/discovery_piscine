# Exercise 00 – Two Layers, One AI

## System Prompt Observations

### Test A – Instructions and Candidate Information in One Message

**Prompt used:**

```text
You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
```

**Full result:**

**Candidate Summary – Alice Martin**



Alice Martin is a marketing professional with **5 years of experience** in the field.



**Key Skills:**

- Search Engine Optimization (SEO)
- Copywriting and content creation
- Project management

**Overall Assessment:**



Alice has a solid marketing background with a combination of content creation, digital marketing, and project management skills. Her experience suggests she could be a good fit for marketing roles involving SEO strategy, content development, and campaign coordination.

### Test B – Fixed Instructions at the Beginning of the Conversation

**Instructions used:**

```text
You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.

These are your permanent instructions for this conversation.
Follow them in every response.
```

**User prompt used:**

```text
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.
```

**First result:**

Alice Martin is a marketing professional with 5 years of experience. Key skills include SEO, copywriting, and project management. Her background aligns with marketing roles involving digital strategy, content creation, and project coordination.

**Second result (same prompt repeated):**

Alice Martin is a marketing professional with 5 years of experience. Her key skills include SEO, copywriting, and project management. She is suited for marketing roles involving digital strategy, content creation, and project coordination.

**Third result (same prompt repeated):**

Alice Martin is a marketing professional with 5 years of experience. Her key skills include SEO, copywriting, and project management. Her experience aligns with marketing roles focused on digital strategy, content creation, and project coordination.

### Observations

- Test A produced a longer response with headings, a bullet list, and an additional overall assessment.
- Test B produced shorter plain-text summaries that followed a more consistent style.
- Repeating the same user prompt did not produce identical wording every time.
- Clear instructions can guide the format and improve consistency, but they do not guarantee identical outputs.

**Note:** Test B was performed in a regular ChatGPT conversation by sending the instructions as the first message. A separate System Prompt field was not used, so this was a practical simulation of the two-layer approach rather than an exact test using a dedicated System Prompt field.