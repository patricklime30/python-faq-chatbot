import re

def parse_faq_text(text):
    """
    Convert extracted text into question-answer pairs
    """

    faq_list = []

    # Split using Q:
    sections = re.split(
        r"Q:",
        text,
        flags=re.IGNORECASE
    )

    for section in sections:

        if "A:" in section:

            question, answer = section.split("A:", 1)

            question = question.strip()

            answer = answer.strip()

            if question and answer:

                faq_list.append(
                    {
                        "question": question,
                        "answer": answer
                    }
                )

    return faq_list