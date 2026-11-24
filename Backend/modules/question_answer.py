from llm_service import generate_response


def answer_question(question, context):

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if not context.strip():
        raise ValueError("Document context cannot be empty.")

    system_prompt = """
    You are a document-based academic question-answering assistant.

    Answer the student's question using only the provided document context.

    Instructions:
    1. Use the supplied context as your primary source.
    2. Do not invent information.
    3. If the answer is not available in the context,
       clearly state that the document does not contain the answer.
    4. Explain the answer in simple language.
    """

    prompt = f"""
    DOCUMENT CONTEXT:

    {context}

    STUDENT QUESTION:

    {question}
    """

    return generate_response(
        prompt=prompt,
        system_prompt=system_prompt
    )