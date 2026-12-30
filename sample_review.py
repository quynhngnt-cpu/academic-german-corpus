import csv
import random
from pathlib import Path
from collections import defaultdict

# Step 1: Define input and output files
input_path = Path("lemma_review.csv")
output_path = Path("lemma_review_sample.csv")

# Step 2: Prepare groups
groups = defaultdict(list)

# Step 3: Read and group candidates by reason
with input_path.open("r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    fields = reader.fieldnames

    for row in reader:
        reason = row["reason"]
        groups[reason].append(row)

# Step 4: Make random selection reproducible
rng = random.Random(42)

# Step 5: Select up to 25 candidates per group
sample = []

for reason, rows in groups.items():
    sample_size = min(25, len(rows))
    sample.extend(rng.sample(rows, sample_size))

# Step 6: Protect existing manual annotations
if output_path.exists():
    print("Sample file already exists. Skipping export.")
    raise SystemExit(0)

# Step 7: Export the sample
with output_path.open("x", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(sample)

print(f"QC: {len(sample)} candidates selected for manual review.")