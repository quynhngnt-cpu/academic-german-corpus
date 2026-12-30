# Academic German Corpus

A Python-based corpus linguistics project investigating German
academic language in educational research articles.

The project combines PDF text extraction, linguistic preprocessing,
lemma frequency analysis and systematic quality control using spaCy.

Particular attention is given to the evaluation of automatic
linguistic annotations, including German nominalization,
capitalization, inflection and part-of-speech tagging.

## Corpus Statistics

| Metric | Value |
|---|---:|
| Academic articles | 10 |
| Total tokens | 115,333 |
| Observed POS categories | 16 |
| Automatically flagged occurrences | 902 |
| Flagged token proportion | 0.78% |
| Manually reviewed candidates | 51 |

The flagged proportion represents the output of heuristic
quality-control checks and does not constitute an overall
annotation error rate.

## Processing Pipeline

| Stage | Script | Description |
|---|---|---|
| 1 | `main.py` | PDF text extraction and cleaning |
| 2 | `tokenize_corpus.py` | Sentence segmentation, tokenization, lemmatization and POS tagging |
| 3 | `frequency_analysis.py` | Frequency analysis by lemma and POS |
| 4 | `quality_control.py` | Frequency validation and detection of unusual annotations |
| 5 | `lemma_review.py` | Reconstruction of sentence contexts for manual review |
| 6 | `sample_review.py` | Stratified random sampling of flagged candidates |
| 7 | `docs/visualize_errors.py` | Visualization of aggregated evaluation results |

## Linguistic Evaluation

An exploratory error analysis was conducted on a stratified
random sample of 51 automatically flagged occurrences.

Of these, 34 were classified as German linguistic annotation
issues according to the project's annotation guidelines.

| Error category | Frequency | Percentage |
|---|---:|---:|
| Capitalization | 15 | 44.12% |
| Lemmatization | 12 | 35.29% |
| POS tagging | 7 | 20.59% |
| **Total** | **34** | **100.00%** |

![Distribution of linguistic phenomena](docs/figures/linguistic_phenomena.png)

Nominalization-related phenomena accounted for 20 of the
34 annotation issues (58.82%).

These findings describe the reviewed sample and cannot be
generalized to the entire corpus.

### Evaluation Resources

- [Full Error Analysis Report](docs/lemma_error_analysis.md)
- [Annotation Guidelines](docs/annotation_guidelines.md)
- [Aggregated Evaluation Data](evaluation/error_summary.csv)
- [Visualization Script](docs/visualize_errors.py)

## Repository Structure

| File or directory | Purpose |
|---|---|
| `docs/` | Scientific documentation and evaluation reports |
| `docs/figures/` | Statistical visualizations |
| `evaluation/` | Aggregated evaluation results |
| `main.py` | PDF extraction and text preprocessing |
| `tokenize_corpus.py` | Linguistic annotation |
| `frequency_analysis.py` | Lemma frequency analysis |
| `quality_control.py` | Automated quality-control checks |
| `lemma_review.py` | Contextual annotation review |
| `sample_review.py` | Reproducible candidate sampling |
| `requirements.txt` | Python dependencies |

### Data Availability

Source PDFs, extracted texts, token-level annotations and
manual review spreadsheets are excluded from this repository.

Aggregated evaluation results, annotation guidelines and
visualization scripts are provided to support methodological
transparency and reproducibility.

## Installation and Usage

### 1. Environment Setup

The project was developed using Python 3.14.5.

Create and activate a virtual environment on macOS.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required dependencies and German language model.

```bash
python -m pip install -r requirements.txt
python -m spacy download de_core_news_sm
```

### 2. Corpus Processing

Create the input directory.

```bash
mkdir -p papers
```

Place German-language academic PDFs that you are permitted
to process in `papers/`.

Run the processing pipeline from the repository root.

```bash
python main.py
python tokenize_corpus.py
python frequency_analysis.py
python quality_control.py
```

### 3. Manual Evaluation

Generate the contextual review dataset and stratified sample.

```bash
python lemma_review.py
python sample_review.py
```

Existing review files are protected against accidental
overwriting. Archive previous review files before generating
a new sample.

### 4. Reproducing the Figures

The statistical figures can be regenerated independently
using the aggregated evaluation data included in this repository.

```bash
python docs/visualize_errors.py
```

Generated figures are stored in `docs/figures/`.

## Limitations

- The corpus contains ten academic articles from a single
  disciplinary domain.
- PDF extraction may introduce formatting and segmentation errors.
- Scanned documents requiring OCR are outside the current scope.
- Automatic linguistic annotations may contain systematic errors.
- English abstracts, bibliographic references and publication
  metadata may influence frequency distributions.
- The evaluation uses a stratified sample of automatically
  flagged candidates.
- The reported percentages cannot establish corpus-wide
  annotation accuracy.
- Reproducing the complete corpus analysis requires access
  to the original source documents.