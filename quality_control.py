import csv
from pathlib import Path

#locate the folder:
input_folder = Path("tokenized_texts")

#find all csv files:
csv_files = sorted(input_folder.glob("*.csv")) #sorted(): put the matching files in an order

#start counting total tokens:
total_tokens = 0
#visit each csv file:
for file_path in csv_files:
    with file_path.open("r", encoding= "utf-8", newline ="") as file: #open the current file
        reader = csv.reader(file) #read its row
        next(reader) #skip the header
        row_count = sum(1 for row in reader)
        total_tokens = total_tokens + row_count
print(total_tokens)

frequency_path = Path("frequency_results/lemma_frequency.csv")

with frequency_path.open("r", encoding = "utf-8", newline="") as file:
    reader = csv.DictReader(file)
    token_frequency = sum(int(row["frequency"]) for row in reader)
print(token_frequency)

#check whether both total match:
if total_tokens - token_frequency == 0:
    print("QC 6.1: PASSED")
else:
    print("QC 6.1: FAILED. Token counts do not match")



