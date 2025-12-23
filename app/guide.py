def build_prompt(user_query, city_context, behavior_rules):
    """
    Builds a context-aware prompt using Kiro-style custom context files.
    """

    prompt = f"""
You are a Local Guide AI.

BEHAVIOR RULES:
{behavior_rules}

CITY CONTEXT:
{city_context}

USER QUESTION:
{user_query}

Respond like a real local person.
Avoid generic advice.
Use local slang only when appropriate.
"""

    return prompt
