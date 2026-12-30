# An Exploratory Analysis of Lemmatization and POS Tagging Errors in German Academic Texts

## Abstract

This study investigates potential inconsistencies in automatic
lemmatization and part-of-speech (POS) tagging within a corpus
of German academic texts in educational sciences.

The corpus consists of 10 academic documents containing
115,333 tokens. A rule-based quality-control procedure identified
902 candidates for further inspection.

A stratified random sample of 51 candidates was manually
annotated and subsequently reviewed with AI assistance.

The analysis revealed recurring inconsistencies involving
nominalization, inflection, capitalization and grammatical
category assignment.

The findings provide an exploratory assessment of linguistic
annotation challenges in German academic language.

## 1. Introduction

Automatic linguistic annotation facilitates the quantitative
analysis of large textual datasets. However, the reliability
of downstream corpus analyses depends partly on the quality
of the underlying annotations.

German academic language presents several challenges for
automatic linguistic processing, including complex morphological
structures, nominalizations, compound nouns and multilingual
bibliographic material.

This study examines inconsistencies encountered during the
construction of a German academic corpus using Python and spaCy.

## 2. Research Questions

The analysis addresses three research questions:

1. Which types of annotation inconsistencies occur among
   automatically flagged tokens?

2. Which linguistic phenomena are most frequently associated
   with the identified inconsistencies?

3. How can the findings inform subsequent corpus processing
   and quality-control procedures?

## 3. Corpus Description

| Property | Value |
|---|---|
| Number of documents | 10 |
| Academic domain | Educational sciences |
| Primary language | German |
| Total tokens | 115,333 |
| Observed POS categories | 16 |
| NLP library | spaCy |
| Language model | de_core_news_sm |
| Input format | PDF |
| Annotation format | CSV |

The corpus includes academic prose, bibliographic references,
English-language abstracts and publication metadata.

Token counts include punctuation and other non-space tokens.

## 4. Methodology

### 4.1 Text Processing

The corpus processing pipeline consists of the following stages:

1. PDF text extraction
2. Text preprocessing and normalization
3. Sentence segmentation
4. Tokenization
5. Lemmatization
6. Part-of-speech tagging
7. Frequency analysis
8. Quality control

### 4.2 Automated Quality Control

A rule-based procedure was implemented to identify potentially
inconsistent linguistic annotations.

The following criteria were applied:

| Criterion | Detection objective |
|---|---|
| Missing annotations | Empty tokens, lemmas or invalid POS tags |
| Unicode inconsistencies | Potential extraction artefacts |
| Noun capitalization | Lowercase lemmas assigned to capitalized nouns |
| Verb morphology | Alphabetic verb lemmas without a final -n |

The verb morphology heuristic is based on the typical
morphological structure of German infinitives.

These rules identify candidates requiring contextual inspection.
A warning alone does not establish an annotation error.

### 4.3 Candidate Selection

The automated procedure identified 902 candidates.

| Metric | Value |
|---|---:|
| Total tokens | 115,333 |
| Flagged occurrences | 902 |
| Flagged proportion | 0.78% |

The flagged proportion was calculated as follows:

$$
P_{flagged} = \frac{902}{115333} \times 100
\approx 0.78\%
$$

This proportion describes the output of the detection
heuristics and cannot be interpreted as the model's error rate.

### 4.4 Sampling Strategy

Stratified random sampling was performed according to the
automatically generated warning categories.

A maximum of 25 occurrences was selected from each category
using Python's random sampling functionality without replacement.

A fixed random seed of 42 was used to support reproducibility.

| Sampling category | Sample size |
|---|---:|
| Possible noun capitalization inconsistency | 25 |
| Possible inflected verb lemma | 25 |
| Empty lemma | 1 |
| **Total** | **51** |

### 4.5 Manual Annotation

Each selected token was examined within its reconstructed
sentence context.

The manual evaluation considered the following properties:

- Original surface form
- Predicted lemma
- Predicted POS tag
- Syntactic and semantic context
- Potential preprocessing artefacts

Initial manual annotation was followed by AI-assisted
secondary review.

The classification criteria are documented in the
[Annotation Guidelines](annotation_guidelines.md).

### 4.6 Computational Environment

The analysis was conducted using the following software
environment:

| Component | Version |
|---|---|
| Python | 3.14.5 |
| PyMuPDF | 1.28.2 |
| spaCy | 3.8.16 |
| de_core_news_sm | 3.8.0 |
| Matplotlib | 3.11.2 |

Random sampling was performed using a fixed seed of 42.
Re-execution of the sampling procedure on the same input
dataset reproduced all 51 selected token occurrences
in the same order.

## 5. Results

### 5.1 Sample Composition

Of the 51 reviewed candidates, 16 occurrences were classified
as foreign-language material and one as punctuation.

The remaining 34 occurrences were classified as annotation
issues according to the project-specific guidelines.

| Review outcome | Frequency | Percentage |
|---|---:|---:|
| German annotation issues | 34 | 66.67% |
| Foreign-language material | 16 | 31.37% |
| Punctuation | 1 | 1.96% |
| **Total** | **51** | **100.00%** |

### 5.2 Distribution of Annotation Issues

The following analysis considers the 34 occurrences classified
as German annotation issues.

| Error category | Absolute frequency | Relative frequency |
|---|---:|---:|
| Capitalization | 15 | 44.12% |
| Lemmatization | 12 | 35.29% |
| POS tagging | 7 | 20.59% |
| **Total** | **34** | **100.00%** |

![Distribution of annotation issues](figures/error_distribution.png)

*Figure 1. Absolute frequencies of annotation issues among
34 reviewed token occurrences.*

Capitalization inconsistencies constituted the largest
category within the evaluated sample, followed by
lemmatization and POS tagging inconsistencies.

### 5.3 Distribution of Linguistic Phenomena

The identified annotation issues were additionally grouped
according to their associated linguistic phenomena.

| Linguistic phenomenon | Frequency | Percentage |
|---|---:|---:|
| Nominalized infinitives and related nouns | 11 | 32.35% |
| Nominalized adjectives and participles | 9 | 26.47% |
| Verbal inflection | 4 | 11.76% |
| Proper names | 4 | 11.76% |
| Nominal inflection | 3 | 8.82% |
| Adjective and adverb classification | 3 | 8.82% |
| **Total** | **34** | **100.00%** |

![Distribution of linguistic phenomena](figures/linguistic_phenomena.png)

*Figure 2. Distribution of linguistic phenomena associated
with the 34 reviewed annotation issues.*

Percentages may differ slightly from 100% due to rounding.

Nominalization-related phenomena accounted for 20 of the
34 reviewed annotation issues.

$$
P_{nominalization} = \frac{20}{34} \times 100
\approx 58.82\%
$$

This finding reflects the composition of the selected sample
and the annotation conventions adopted in this project.

### 5.4 Representative Examples

| Token | Predicted lemma | Reference lemma | Issue |
|---|---|---|---|
| lässt | lässt | lassen | Verbal inflection |
| erfolgte | erfolgt | erfolgen | Verbal inflection |
| Dispositionen | dispositione | Disposition | Nominal inflection |
| Lernen | lernen | Lernen | Capitalization |
| Handeln | handeln | Handeln | Capitalization |
| Studierenden | studierend | Studierende | Nominalization |

Examples of POS tagging inconsistencies:

| Token | Predicted POS | Reference POS |
|---|---|---|
| Weinert | VERB | PROPN |
| Beuße | VERB | PROPN |
| routinierte | VERB | ADJ |
| bewusst | VERB | ADJ |

## 6. Discussion

### 6.1 Nominalization

Nominalization (Substantivierung) emerged as a recurring
phenomenon within the reviewed sample.

German nominalized infinitives may share their morphological
form with corresponding verbs while differing in capitalization
and grammatical function.

Examples include:

- das Lernen / wir lernen
- das Handeln / sie handeln
- das Denken / wir denken

Under the conventions adopted in this project, nominalized
forms retain their noun capitalization.

Some observed discrepancies may therefore reflect differences
between annotation conventions rather than failures of
grammatical analysis.

### 6.2 Inflection

Several predicted lemmas retained inflected forms or exhibited
unexpected morphological transformations.

For example, the finite verb *lässt* was retained as its own
lemma instead of being assigned the infinitive *lassen*.

Such inconsistencies may affect lemma-based frequency counts
by distributing occurrences of the same lexical item across
multiple representations.

### 6.3 Proper Names and Grammatical Classification

Proper names occurring in academic references were occasionally
assigned verbal or common noun categories.

The distinction between adjectives, participles and verbs
also required contextual interpretation.

These observations illustrate the importance of inspecting
grammatical context during annotation evaluation.

### 6.4 Multilingual Material

English-language material accounted for 31.37% of the
reviewed candidates.

The corpus contained English abstracts, bibliographic titles,
publication notices and embedded English terminology.

The application of German-specific morphological heuristics
to such material generated additional review candidates.

This observation suggests that language-aware preprocessing
could improve the specificity of quality-control procedures.

## 7. Limitations

Several limitations must be considered when interpreting
the results.

- The corpus contains only 10 academic documents.
- Sampling was restricted to automatically flagged candidates.
- The sampling strategy disproportionately represents
  particular warning categories.
- Repeated lexical items contribute multiple observations.
- Unflagged annotation errors were not systematically examined.
- Annotation conventions may influence error classification.
- Annotation guidelines were refined during the review process.
- Independent human inter-annotator agreement was not assessed.
- PDF extraction and preprocessing may introduce additional
  inconsistencies.

Consequently, the results cannot establish overall model
accuracy or the prevalence of individual error types across
the entire corpus.

## 8. Implications for Corpus Processing

The findings support the following engineering recommendations:

1. Preserve original surface forms alongside predicted lemmas.
2. Distinguish German academic prose from multilingual and
   bibliographic material where appropriate.
3. Evaluate nominalized forms using explicit annotation
   conventions.
4. Maintain traceability between annotations and source
   document locations.
5. Apply contextual inspection before introducing automatic
   correction rules.

## 9. Conclusion

This exploratory analysis identified recurring annotation
inconsistencies involving nominalization, capitalization,
inflection and grammatical classification.

Nominalization-related phenomena represented the largest
linguistic group within the evaluated annotation issues.

The findings demonstrate the practical value of combining
automated quality-control heuristics with contextual
linguistic evaluation.

## 10. Technical References

- [spaCy German Language Models](https://spacy.io/models/de)
- [spaCy Lemmatizer](https://spacy.io/api/lemmatizer)
- [spaCy EditTreeLemmatizer](https://spacy.io/api/edittreelemmatizer)
- [Universal Dependencies: German](https://universaldependencies.org/de/)
- [Universal POS Tags](https://universaldependencies.org/u/pos/)
- [Python Random Sampling](https://docs.python.org/3/library/random.html)