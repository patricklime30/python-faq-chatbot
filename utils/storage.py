import json
import os

DATABASE_PATH = "database/faq.json"

def save_faq(faq, mode):
    
    os.makedirs("database", exist_ok=True)

    if mode == "Replace existing FAQ":
        
        with open(DATABASE_PATH, "w", encoding="utf-8") as f:

            json.dump(
                faq,
                f,
                indent=4,
                ensure_ascii=False
            )

    else:
        # Load existing FAQ if it exists
        existing_faq = []

        with open(DATABASE_PATH, "r", encoding="utf-8") as f:
            existing_faq = json.load(f)

        # Append new FAQ entries
        faq_dict = {}

        for item in existing_faq:
            faq_dict[item["question"]] = item

        for item in faq:
            faq_dict[item["question"]] = item  # Update if question already exists

        existing_faq = list(faq_dict.values())
        
        with open(DATABASE_PATH, "w", encoding="utf-8") as f:

            json.dump(
                existing_faq,
                f,
                indent=4,
                ensure_ascii=False
            )


def load_faq():

    if not os.path.exists(DATABASE_PATH):

        return []

    with open(DATABASE_PATH, "r", encoding="utf-8") as f:

        return json.load(f)
