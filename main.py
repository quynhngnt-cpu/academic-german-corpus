import re
import pymupdf
from pathlib import Path
from collections import Counter

papers_folder = Path("papers")
cleaned_folder = Path("cleaned_texts")
cleaned_folder.mkdir(exist_ok=True)

def normalize_ligatures(text):
    replacements = {
        "\ufb00": "ff",
        "\ufb01": "fi",
        "\ufb02": "fl",
        "\ufb03": "ffi",
        "\ufb04": "ffl",
        "\ufb05": "st",
        "\ufb06": "st"
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text

def normalize_margin_text(text):
    """Normalize changing numbers so repeated headers/footers can match."""
    text = text.strip()
    text = re.sub(r"\d+", "#", text)
    text = re.sub(r"\s+", " ", text)
    return text

def inspect_text(text):
    checks = {
        "soft hyphens": re.findall(r"\u00ad", text),
        "hyphen before newline": re.findall(r"\w[-‐]\n\w", text),
        "3+ newlines": re.findall(r"\n{3,}", text),
        "multiple spaces": re.findall(r" {2,}", text),
    }

    for name, matches in checks.items():
        print(f"{name}: {len(matches)}")

pdf_files = sorted(papers_folder.glob("*.pdf"))

for pdf_path in pdf_files:
    print(f"\nProcessing: {pdf_path.name}")

    # ---------------------------------------------------------
    # PASS 1: Find repeated text in the page margins
    # ---------------------------------------------------------
    margin_counter = Counter()

    with pymupdf.open(pdf_path) as document:
        for page in document:
            page_height = page.rect.height

            # Use a set so one pattern counts at most once per page.
            patterns_on_this_page = set()

            for block in page.get_text("blocks", sort=True):
                x0, y0, x1, y1, text, _, block_type = block

                if block_type != 0:
                    continue

                in_margin = (
                    y1 < page_height * 0.10
                    or y0 > page_height * 0.90
                )

                if in_margin:
                    normalized = normalize_margin_text(text)

                    if normalized:
                        patterns_on_this_page.add(normalized)

            margin_counter.update(patterns_on_this_page)

    # A margin pattern must occur on at least 2 pages.
    repeated_margin_texts = {
        text
        for text, count in margin_counter.items()
        if count >= 2
    }

    print("Repeated margin patterns:")
    for text in sorted(repeated_margin_texts):
        print(f"  {text!r} -> {margin_counter[text]} pages")

    # ---------------------------------------------------------
    # PASS 2: Extract text while removing repeated page furniture
    # ---------------------------------------------------------
    page_texts = []

    with pymupdf.open(pdf_path) as document:
        for page in document:
            page_height = page.rect.height
            kept_blocks = []

            for block in page.get_text("blocks", sort=True):
                x0, y0, x1, y1, text, _, block_type = block

                if block_type != 0:
                    continue

                in_margin = (
                    y1 < page_height * 0.10
                    or y0 > page_height * 0.90
                )

                if in_margin:
                    # Remove bare page numbers.
                    if re.fullmatch(r"\s*\d+\s*", text):
                        continue

                    # Remove repeated headers/footers.
                    normalized = normalize_margin_text(text)

                    if normalized in repeated_margin_texts:
                        continue

                kept_blocks.append(text.strip())

            page_texts.append("\n\n".join(kept_blocks))

    full_text = "\n\n".join(page_texts)
    full_text = normalize_ligatures(full_text)
    full_text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]", "", full_text)

    # ---------------------------------------------------------
    # Repair words split across PDF lines
    # ---------------------------------------------------------

    # Soft-hyphen line breaks.
    clean_text = re.sub(
        r"\u00ad[ \t]*\n[ \t]*(?=\w)",
        "",
        full_text,
    )
    clean_text = clean_text.replace("\u00ad", "")

    # Ordinary hyphenated line breaks.
    # Preserve constructions such as "Sprach- und ...".
    clean_text = re.sub(
        r"(?<=[a-zäöüß])[-‐][ \t]*\n[ \t]*"
        r"(?!(?:und|oder|bzw)\b)(?=[a-zäöüß])",
        "",
        clean_text,
    )

    # ---------------------------------------------------------
    # Normalize whitespace
    # ---------------------------------------------------------

    # Single line breaks become spaces.
    # Double line breaks remain paragraph/block boundaries.
    clean_text = re.sub(r"(?<!\n)\n(?!\n)", " ", clean_text)

    clean_text = re.sub(r"[ \t]+", " ", clean_text)
    clean_text = re.sub(r"\n{3,}", "\n\n", clean_text)
    clean_text = clean_text.strip()

    print("\nQuality control:")
    inspect_text(clean_text)

    output_path = cleaned_folder / f"{pdf_path.stem}.txt"
    output_path.write_text(clean_text + "\n", encoding="utf-8")

    print("Saved:", output_path)

print("\nDone!")