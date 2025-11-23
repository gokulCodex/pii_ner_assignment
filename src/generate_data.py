import json
import random
import string
from pathlib import Path

PII_LABELS = ["CREDIT_CARD", "PHONE", "EMAIL", "PERSON_NAME", "DATE"]
NON_PII_LABELS = ["CITY", "LOCATION"]

def random_name():
    first = random.choice(["ravi", "gokul", "sneha", "arun", "meera", "john"])
    last = random.choice(["kumar", "sharma", "reddy", "iyer", "doe"])
    return f"{first} {last}"

def random_email(name):
    handle = name.replace(" ", "")
    domain = random.choice(["gmail", "yahoo", "outlook"])
    return f"{handle}@{domain}.com"

def random_phone_words():
    digits = [random.choice(["zero","one","two","three","four","five","six","seven","eight","nine"]) for _ in range(10)]
    return " ".join(digits)

def random_credit_card_words():
    # 16 "digits" as words
    digits = [random.choice(["zero","one","two","three","four","five","six","seven","eight","nine"]) for _ in range(16)]
    return " ".join(digits)

def random_date_words():
    day = random.randint(1, 28)
    month = random.choice(["january","february","march","april","may","june","july"])
    year = random.randint(1990, 2025)
    return f"{day} {month} {year}"

def make_noisy_utt(i):
    templates = [
        "my email is {EMAIL} please contact me",
        "this is {PERSON_NAME} calling from {CITY}",
        "my phone number is {PHONE}",
        "my credit card number is {CREDIT_CARD}",
        "i was born on {DATE}",
        "i live in {CITY} near the {LOCATION}"
    ]
    text_template = random.choice(templates)

    # pick random values
    name = random_name()
    email = random_email(name)
    phone = random_phone_words()
    cc = random_credit_card_words()
    date = random_date_words()
    city = random.choice(["chennai", "bangalore", "mumbai", "delhi"])
    location = random.choice(["central station", "mall", "bus stand", "airport"])

    replacements = {
        "PERSON_NAME": name,
        "EMAIL": email.replace(".", " dot ").replace("@", " at "),  # noisy stt style
        "PHONE": phone,
        "CREDIT_CARD": cc,
        "DATE": date,
        "CITY": city,
        "LOCATION": location
    }

    entities = []
    text = text_template
    for label, value in replacements.items():
        placeholder = "{" + label + "}"
        if placeholder in text:
            # replace once
            idx = text.index(placeholder)
            # build final text by replacing placeholder
            text = text.replace(placeholder, value, 1)

    # Once placeholders replaced, compute entities by searching again
    for label, value in replacements.items():
        # value may appear multiple times; we only tag the first match for simplicity
        idx = text.find(value)
        if idx != -1:
            start = idx
            end = idx + len(value)
            entities.append({"start": start, "end": end, "label": label})

    # extra noise: lowercase, no punctuation
    text = text.lower()

    return {
        "id": f"utt_{i:04d}",
        "text": text,
        "entities": entities
    }

def write_split(path, n_examples, start_index=0):
    path = Path(path)
    with path.open("w", encoding="utf-8") as f:
        for i in range(start_index, start_index + n_examples):
            ex = make_noisy_utt(i)
            f.write(json.dumps(ex) + "\n")

if __name__ == "__main__":
    Path("data").mkdir(exist_ok=True)
    write_split("data/train.jsonl", n_examples=800, start_index=0)
    write_split("data/dev.jsonl", n_examples=150, start_index=10000)
