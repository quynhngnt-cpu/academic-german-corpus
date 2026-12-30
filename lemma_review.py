import csv
from pathlib import Path
from collections import defaultdict

#sentence reconstruction
input_folder = Path("tokenized_texts")
sentences = defaultdict(list)
csv_files = sorted(input_folder.glob("*_tokens.csv"))

for file_path in csv_files:
    with file_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            key = (file_path.name, row["sentence_id"])
            sentences[key].append(row["token"])

key = ("01_Becker_2026_tokens.csv", "67")

print(" ".join(sentences[key]))

#retrieve sentences
review_path = Path("unusual_lemmas.csv")

with review_path.open("r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        key = (row["source_file"], row["sentence_id"])

        sentence = " ".join(sentences[key])

        

#export the review dataset
output_path = Path("lemma_review.csv")

if output_path.exists():
    print("QC 6.2.5: Review file already exists. Skipping export.")
    raise SystemExit(0)

with review_path.open("r", encoding="utf-8-sig", newline="") as file, \
     output_path.open("x", encoding="utf-8-sig", newline="") as output:

    reader = csv.DictReader(file)
    fields = reader.fieldnames + [
        "sentence",
        "error_type",
        "correction",
        "comment"
    ]
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()

    for row in reader:
        key = (row["source_file"], row["sentence_id"])

        row["sentence"] = " ".join(sentences[key])

        row["error_type"] = ""
        row["correction"] = ""
        row["comment"] = ""
        writer.writerow(row)
        

print("QC 6.2.5: Saved lemma_review.csv")