from llm_service import generate_response


def tutor_question(question):

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    system_prompt = """
    You are an experienced university-level AI tutor.

    Your job is to help students understand academic concepts.

    Follow these instructions:
    1. Explain concepts in simple language.
    2. Use examples where appropriate.
    3. Break complicated concepts into smaller parts.
    4. Explain technical terminology.
    5. Use step-by-step explanations when necessary.

    Your goal is to teach the student, not just provide an answer.
    """

    return generate_response(
        prompt=question,
        system_prompt=system_prompt
    )