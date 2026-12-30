import csv
import unicodedata
from collections import Counter
from pathlib import Path


# Input and output locations (run from the repository root).
input_folder = Path("tokenized_texts")
frequency_path = Path("frequency_results/lemma_frequency.csv")
output_path = Path("unusual_lemmas.csv")

# Use the same input pattern as frequency_analysis.py.
# Universal POS tags used by spaCy (including SPACE).
valid_pos = set("ADJ ADP ADV AUX CCONJ DET INTJ NOUN NUM PART PRON PROPN PUNCT SCONJ SYM VERB X SPACE".split())


def unicode_issues(text):
    """Detect specific Unicode artefacts, not unfamiliar characters."""
    reasons = []
    if "\ufffd" in text:
        reasons.append("Unicode replacement character")
    if any(unicodedata.category(c) == "Cc" for c in text):
        reasons.append("Control character")
    if any("\ufb00" <= c <= "\ufb06" for c in text):
        reasons.append("Latin presentation ligature")
    return reasons


def check_quality():
    csv_files = sorted(input_folder.glob("*_tokens.csv"))
    if not csv_files:
        raise ValueError(f"No tokenized CSV files found in {input_folder}")

    expected_frequency = Counter()
    unusual_rows = []
    required_fields = {"sentence_id", "token", "lemma", "pos"}

    # Read each tokenized file once for both 6.1 and 6.2.
    for file_path in csv_files:
        with file_path.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            if not required_fields.issubset(reader.fieldnames or []):
                raise ValueError(f"Missing token columns in {file_path}")

            for row_number, row in enumerate(reader, start=1):
                if None in row or any(row[field] is None for field in required_fields):
                    raise ValueError(f"Malformed record {row_number} in {file_path}")

                token = row["token"]
                lemma = row["lemma"]
                pos = row["pos"]
                expected_frequency[(lemma, pos)] += 1
                reasons = []

                # 6.2.1 Missing or empty annotations
                if not token.strip():
                    reasons.append("Empty token")
                if not lemma.strip():
                    reasons.append("Empty lemma")
                if pos not in valid_pos:
                    reasons.append("Missing or invalid POS tag")

                # 6.2.2 Unicode and extraction artefacts
                # Inspect both fields: a problem can exist in either one.
                for field, value in (("token", token), ("lemma", lemma)):
                    for issue in unicode_issues(value):
                        reasons.append(f"{field}: {issue}")

                # 6.2.3 Suspicious noun capitalization
                # Only simple alphabetic forms with a capitalized token
                # and a lowercase lemma. This is a review hint, not proof.
                if (pos == "NOUN" and token.isalpha() and lemma.isalpha()
                        and token[0].isupper() and lemma[0].islower()):
                    reasons.append("Possible noun capitalization inconsistency")

                # 6.2.4 Suspicious inflected lemmas
                if pos in {"VERB", "AUX"}:
                    if lemma.isalpha():
                        if not lemma.lower().endswith("n"):
                            reasons.append("Possible inflected verb lemma")

                # Record each suspicious row once, with all its reasons.
                if reasons:
                    unusual_rows.append({
                        "source_file": file_path.name,
                        "record_number": row_number,
                        "sentence_id": row["sentence_id"],
                        "token": token,
                        "lemma": lemma,
                        "pos": pos,
                        "reason": "; ".join(reasons),
                    })

    # 6.1 Verify the frequency table against the tokenized files.
    # Compare every (lemma, POS) pair, not just the grand total.
    if not expected_frequency:
        raise ValueError("The tokenized corpus contains no tokens.")

    actual_frequency = Counter()
    with frequency_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if not {"lemma", "pos", "frequency"}.issubset(reader.fieldnames or []):
            raise ValueError(f"Missing frequency columns in {frequency_path}")
        for row_number, row in enumerate(reader, start=1):
            if None in row or any(row[field] is None for field in ("lemma", "pos", "frequency")):
                raise ValueError(f"Malformed frequency record {row_number}")
            key = (row["lemma"], row["pos"])
            count = int(row["frequency"])
            if count <= 0 or key in actual_frequency:
                raise ValueError(f"Invalid count or duplicate frequency pair: {key!r}")
            actual_frequency[key] = count

    total_tokens = sum(expected_frequency.values())
    token_frequency = sum(actual_frequency.values())
    print(f"Tokenized files: {len(csv_files)}")
    print(f"Total tokens: {total_tokens}")
    print(f"Sum of frequencies: {token_frequency}")

    frequencies_match = expected_frequency == actual_frequency
    if frequencies_match:
        print("QC 6.1: PASSED")
    else:
        print("QC 6.1: FAILED. Frequency table differs from tokenized corpus.")
        mismatches = [key for key in expected_frequency.keys() | actual_frequency.keys()
                      if expected_frequency[key] != actual_frequency[key]]
        print(f"Mismatched lemma/POS pairs: {len(mismatches)}")
        for key in sorted(mismatches)[:5]:
            print(f"  {key!r}: expected {expected_frequency[key]}, found {actual_frequency[key]}")

    # 6.3 Export candidates for manual review (no automatic corrections).
    fields = ["source_file", "record_number", "sentence_id", "token", "lemma", "pos", "reason"]
    with output_path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(unusual_rows)

    print(f"QC 6.2: {len(unusual_rows)} candidates for review "
          f"({len(unusual_rows) / total_tokens:.2%} of tokens)")
    print(f"QC 6.3: Saved {output_path}")
    return frequencies_match

# 6.4 Check representative POS.
def check_pos():
    from collections import defaultdict

    pos_groups = defaultdict(list)
    csv_files = sorted(input_folder.glob("*_tokens.csv"))

    for file_path in csv_files:
        with file_path.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                pos = row["pos"]
                pos_groups[pos].append(row)
    print(f"QC 6.4: Tokens grouped into {len(pos_groups)} POS categories")
    print(sorted(pos_groups.keys()))  
    
    return pos_groups


if __name__ == "__main__":
    try:
        passed = check_quality()
        pos_groups = check_pos()
    except (OSError, ValueError, csv.Error) as error:
        raise SystemExit(f"QC stopped: {error}")
    if not passed:
        raise SystemExit(1)

    