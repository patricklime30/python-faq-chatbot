from sentence_transformers import SentenceTransformer
from sentence_transformers import util

model = SentenceTransformer("all-MiniLM-L6-v2")

def create_embeddings(faq_data):

    questions = [item["question"] for item in faq_data]

    embeddings = model.encode(
        questions,
        convert_to_tensor=True
    )

    return embeddings


def search_faq(
    user_question,
    faq_data,
    question_embeddings,
    threshold=0.6
):

    user_embedding = model.encode(
        user_question,
        convert_to_tensor=True
    )

    scores = util.cos_sim(
        user_embedding,
        question_embeddings
    )[0]


    best_index = scores.argmax().item()

    best_score = scores[best_index].item()

    if best_score >= threshold:

        return {
            "answer": faq_data[best_index]["answer"],
            "score": best_score
        }

    return {
        "answer": "Sorry, I could not find an answer.",
        "score": best_score
    }
