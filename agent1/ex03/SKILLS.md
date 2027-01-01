# Skills

## Chosen Approach

I used a fixed set of instructions at the beginning of the conversation to guide the AI toward concise, consistent candidate summaries. Compared with Test A, the outputs in Test B were shorter and more similar in style, showing how clear instructions can improve consistency when processing multiple CVs. For this test, I simulated a System Prompt in a normal ChatGPT conversation rather than using a separate System Prompt field.

## Chosen Format

```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

I chose this format because its consistent labeled fields make candidate information easier for ATS software to extract and compare.

## Robustness Rules

1. **Define a fixed structure:** Clearly specify the required fields, their order, and the expected format so the AI follows the same structure for every candidate.

2. **Handle missing information explicitly:** Tell the AI to use "Not provided" when information is missing and never invent or assume candidate details.

3. **Separate content rules from format rules:** Define which information must be included independently from how it should be presented. This helps maintain consistent information across different output formats.