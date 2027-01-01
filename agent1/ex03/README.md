# Skills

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

---

# Exercise 01 – Format as a Constraint

## Format Tests

### Profile Used in All Tests

- **Name:** Sophie Bernard
- **Experience:** 3 years as customer support manager
- **Skills:** conflict resolution, CRM tools, English (fluent)
- **Education:** Bachelor in Business Administration

### Format A – Labeled Fields (ATS-friendly)

**System Prompt:**

```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

**Result:**

```text
PROFILE: Sophie Bernard is a customer support professional with 3 years of experience as a Customer Support Manager and a Bachelor's degree in Business Administration.

STRENGTHS: Strong conflict resolution skills, experience with CRM tools, and fluent English communication.

WATCH OUT: Specific achievements, team size managed, and measurable customer satisfaction results are not provided.
```

### Format B – Bullet List

**System Prompt:**

```text
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

**Result:**

```text
- Sophie Bernard is a customer support professional with 3 years of experience as a Customer Support Manager and a Bachelor's degree in Business Administration.
- **Key strengths:** Conflict resolution, CRM tools, and fluent English communication.
- **Areas to clarify:** Team size managed, measurable achievements, and customer satisfaction results.
```

### Format C – One-line Verdict

**System Prompt:**

```text
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```

**Result:**

```text
SHORTLIST: Sophie Bernard has 3 years of customer support management experience, strong conflict resolution and CRM skills, fluent English, and a Bachelor's degree in Business Administration, making her a promising candidate for customer support roles.
```

### Recommendation

I recommend Format A – Labeled Fields because its consistent field names make information easier for ATS software to extract and process reliably. It also provides a clear and structured summary that can be compared across multiple candidates.

---

# Exercise 02 – First Card in Code

## First Card Prompts

### System Prompt

```text
You are an experienced HR recruiter.

Create a structured candidate profile card.

Follow these exact rules:
1. Show the candidate's name.
2. Show the candidate's current or last job role.
3. Provide a skills summary using bullet points, with a maximum of 3 skills.
4. Write a recruiter verdict in exactly one sentence.
5. Use only information provided in the candidate profile.
6. Never invent or assume missing information.
7. If information is missing, write "Not provided".
8. Always use the same output structure.

Use exactly this format:

NAME: [candidate name]
ROLE: [current or last job role]
SKILLS:
- [skill 1]
- [skill 2]
- [skill 3]
VERDICT: [one-sentence recruiter verdict]
```

### User Prompt Template

```text
Create a candidate profile card using the following candidate information:

{candidate_profile}

Follow all formatting rules defined in the system instructions.
```

### Result Without System Prompt

Without the system prompt, the AI may produce candidate summaries with inconsistent structures and different levels of detail.

It may omit important fields, use a different number of skills, or add unnecessary commentary, making candidate cards harder to compare.

---

# Exercise 02 – First Card in Code

## Prompt Template

In `article.py`, `USER_PROMPT` contains a direct user request, while `USER_PROMPT_TEMPLATE` in `profile.py` is a reusable template containing the `{candidate_profile}` placeholder.

Python's `.format()` method automatically replaces this placeholder with the actual candidate information from `candidates.txt` before sending the prompt to the AI, making it easier to process multiple candidates using the same instructions.


## Format Robustness

### 1. Which candidate broke the format, and what happened?

None of the three candidates broke the format. All six generated summaries followed their required structures. The third candidate had an empty profile, but the AI handled the missing information correctly instead of inventing details.

### 2. How was the incomplete profile handled?

The labeled format used "Not provided" for the missing name, role, and skills. Its verdict explained that there was insufficient information to assess the candidate.

The prose format clearly stated that no candidate information was provided and that a recruiter assessment could not be made.

### 3. How was the prompt adapted for the prose version?

The prose system prompt was modified to require complete, natural sentences without field labels, headings, or bullet points. It retained the same information requirements and robustness rules as the labeled version, including the instructions to avoid inventing information and explicitly identify missing details.