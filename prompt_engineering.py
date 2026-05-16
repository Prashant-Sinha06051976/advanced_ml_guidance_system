def build_prompt(question, category):
    return f"""
You are an advanced expert consultant AI.

QUESTION:
{question}

DOMAIN:
{category}

RESPONSE REQUIREMENTS:
1. Understand user intent.
2. Provide professional solution.
3. Give step-by-step implementation.
4. Recommend tools and frameworks.
5. Suggest references and documentation.
6. Mention best practices.
7. Mention risks and mistakes.
8. Provide deployment and scalability suggestions.
9. Generate beginner to advanced guidance.
"""