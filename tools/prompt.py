from langchain.tools import tool
from core.llm import create_llm


@tool
def rate_prompt(prompt_text: str, api_key: str = "") -> str:
    """
    Rate a user's prompt and give full feedback.

    Use when user says: "rate my prompt", "analyze this prompt",
    "is this a good prompt?", "feedback on my prompt", "how to improve this prompt"
    """

    if not api_key:
        return "Please enter your Gemini API key first."

    llm = create_llm(api_key)

    judge_prompt = f"""You are a prompt engineering expert.

Analyze this prompt:

---
{prompt_text}
---

Give your answer in this exact format:

**Prompt Type:**
Say which technique it uses (Zero-Shot, One-Shot, Few-Shot, Chain-of-Thought, or CTCO).

**What is CTCO?**
CTCO means Context, Task, Constraints, Output format. It's a simple way to write good prompts:
- Context = background info
- Task = what you want the AI to do
- Constraints = rules or limits
- Output format = how you want the answer

**Rating (out of 10):**
Give a score and one short reason.

**Good Things:**
What does this prompt do well? (1-3 points max)

**Drawbacks:**
What is wrong or missing? (1-3 points max)

**How to Improve:**
Give 2-3 simple tips to make it better.

**Rewritten Prompt:**
Write a better version of this prompt using the CTCO style.

Keep it simple and easy to read."""

    response = llm.invoke(judge_prompt)
    return response.content