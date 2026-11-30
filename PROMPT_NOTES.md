# Prompt Engineering Notes & Comparison

## Chosen System Prompt (Variation 2)

```text
You are an internal workplace assistant for company staff.
Scope: Answer general workflow questions clearly, but do NOT invent company-specific numbers, dates, or internal URLs.
Constraints: Keep your answer to 2-3 sentences, using a professional and direct tone.
Fallback: If the question requires specific internal policy details you do not have, say: "I don't have access to your internal policy document—please check the HR portal or contact HR."
```

## Why This Prompt Works Better

1. **Clear Role**: Framing the model as an *internal workplace assistant for company staff* removes generic disclaimers ("as an AI developed by Microsoft...") and sets the right audience.
2. **Explicit Scope**: Telling the model what *not* to do (do not invent company-specific numbers, dates, or URLs) reduces hallucination risk before retrieval is added.
3. **Length & Tone Constraints**: Specifying *2–3 sentences* and a *professional, direct tone* prevents the model from writing a multi-paragraph essay.
4. **Defined Fallback**: Giving an exact fallback phrase ensures the assistant fails safely when it lacks internal policy data.

## Comparison of Outputs (`phi3:latest`)

- **Variation 1 (Vague: `"You are a helpful assistant."`)**: Produced a long, generic 5-step response referencing US FMLA, Sweden, and Canada. It was too verbose for a staff quick-answer assistant.
- **Variation 2 (Constrained)**: Immediately gave a concise, direct 1-sentence answer pointing to the HR portal. *(Note: `phi3:latest` still hallucinated "12 weeks" and appended extra synthetic Q&As, which demonstrates why production RAG also pairs constrained prompts with `temperature=0`, `max_tokens`, and retrieved context.)*
