# Academic German Corpus

A small learning project for building and analysing a German-language academic corpus from PDF documents using Python.

## Pipeline

1. `main.py`: Extracts PDF text with PyMuPDF, removes repeated headers and footers, repairs some line-break hyphenation and normalizes whitespace using regular expressions.
2. `tokenize_corpus.py`: Uses spaCy's German model to segment sentences, tokenize, lemmatize and assign part-of-speech tags. Exports sentence IDs, tokens, lemmas and POS tags as CSV.
3. `frequency_analysis.py`: Counts occurrences by lemma and POS and exports a frequency table.
4. `quality_control.py`: Compares the number of token rows with the sum of the frequencies.

## Setup and usage

Run these commands from the repository root using Python 3 (with a version supported by the dependencies):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m spacy download de_core_news_sm
mkdir -p papers
```

Place German-language PDFs that you are permitted to process in `papers/`, then run:

```bash
python main.py
python tokenize_corpus.py
python frequency_analysis.py
python quality_control.py
```

## Outputs

- `cleaned_texts/`: UTF-8 text files
- `tokenized_texts/`: CSV files containing linguistic annotations
- `frequency_results/lemma_frequency.csv`: Frequencies grouped by lemma and POS

## Limitations

PDF extraction and cleaning are heuristic and may introduce errors, especially with complex layouts or genuine hyphenated words. Scanned PDFs are not handled with OCR. Linguistic annotations are automatic and may contain errors. Frequencies include punctuation and other non-space tokens. The quality-control script checks count consistency, not linguistic accuracy or completeness; use a non-empty input corpus and avoid stale output files when rerunning.

Source papers and derived data are excluded from this repository for copyright reasons. Dependency versions are not pinned, so exact results may vary across installations.
