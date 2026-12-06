import csv
from pathlib import Path #import Path to work with folders and file paths
from collections import Counter #import counter to count how often each token occurs

#Step 1: Define input and output locations
input_folder = Path("tokenized_texts") #folder containing the csv files from tokenization
output_folder = Path("frequency_results") #folder where frequency results will be saved
output_folder.mkdir(exist_ok=True)

#Step 2: Find the tokenized files
#Find all csv files ending with "_tokens.csv"
#sorted() puts the filenames in a consistent order
#glob() returns matching file paths
token_files = sorted(input_folder.glob("*_tokens.csv"))

#Step 3: Prepare the frequency counter
#Create an empty Counter
#It stores each token and its number of occurences
#Example: {"bildung": 3, "lernen": 2}
frequency = Counter()

#Step 4: Read each tokenized file
for token_file in token_files:
    with token_file.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        
        #read each row
        for row in reader:
            lemma = row["lemma"]
            pos = row["pos"]
            frequency[(lemma, pos)] += 1
print(frequency.most_common(10))

#Step 5: Save the frequency results to a csv file
output_path = output_folder / "lemma_frequency.csv"

with output_path.open("w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["lemma", "pos", "frequency"])
    for (lemma, pos), count in frequency.most_common():
        writer.writerow([lemma, pos, count])
    