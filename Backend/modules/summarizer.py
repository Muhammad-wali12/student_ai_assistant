from llm_service import generate_response


def summarize_text(text):

    if not text.strip():
        raise ValueError("Lecture text cannot be empty.")

    system_prompt = """
    You are an academic lecture summarization assistant.

    Summarize the provided lecture in a clear and organized way.

    Include:
    1. Main topic
    2. Important concepts
    3. Key definitions
    4. Important points
    5. Short conclusion

    Use simple language while preserving important information.
    """

    return generate_response(
        prompt=text,
        system_prompt=system_prompt
    )