import csv
import spacy
from pathlib import Path

nlp = spacy.load("de_core_news_sm")

cleaned_folder = Path("cleaned_texts")
output_folder = Path("tokenized_texts")
output_folder.mkdir(exist_ok=True)

text_files = sorted(cleaned_folder.glob("*.txt"))

for text_path in text_files:
    text = text_path.read_text(encoding="utf-8")
    doc = nlp(text)

    output_path = output_folder / f"{text_path.stem}_tokens.csv"

    with output_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["sentence_id", "token", "lemma", "pos"])

        for sentence_id, sentence in enumerate(doc.sents):
            for token in sentence:
                if not token.is_space:
                    writer.writerow([
                        sentence_id,
                        token.text,
                        token.lemma_,
                        token.pos_
                    ])

    print(f"Saved: {output_path}")