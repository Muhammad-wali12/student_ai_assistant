from llm_service import generate_response


def generate_exam(text, number_of_questions=10, difficulty="medium"):

    if not text.strip():
        raise ValueError("Lecture text cannot be empty.")

    if number_of_questions < 1:
        raise ValueError("Number of questions must be positive.")

    if difficulty not in ["easy", "medium", "hard"]:
        raise ValueError("Invalid difficulty level.")

    system_prompt = f"""
    You are a university examination question generator.

    Generate {number_of_questions} questions
    based on the provided lecture material.

    Difficulty level: {difficulty}

    Include a suitable mixture of:
    1. Multiple-choice questions
    2. Short-answer questions
    3. Conceptual questions

    Provide answers in a separate answer key at the end.

    Only use information supported by the lecture material.
    """

    return generate_response(
        prompt=text,
        system_prompt=system_prompt
    )