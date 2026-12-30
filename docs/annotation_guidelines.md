# Annotation Guidelines

## 1. Objective

These guidelines define the criteria for manually reviewing
potential annotation inconsistencies in a German academic
corpus processed with spaCy's `de_core_news_sm` model.

The evaluation focuses on lemmatization, part-of-speech (POS)
tagging and capitalization in German academic language.

## 2. Unit of Analysis

The unit of analysis is an individual token occurrence
within its sentence context.

Each candidate is identified by its source document,
record number and sentence ID.

Repeated occurrences of the same word are evaluated
individually because their grammatical functions may
differ across contexts.

## 3. Annotation Fields

| Field | Description |
|---|---|
| source_file | Source document identifier |
| record_number | Position in the tokenized CSV |
| sentence_id | Sentence identifier within the document |
| token | Original surface form |
| lemma | Automatically predicted lemma |
| pos | Automatically assigned POS tag |
| reason | Automatically generated QC warning |
| sentence | Reconstructed sentence context |
| error_type | Manually assigned classification |
| correction | Proposed correction |
| comment | Linguistic justification |

## 4. Error Taxonomy

### 4.1 LEMMA_ERROR

The predicted lemma differs from the intended base form
beyond capitalization.

| Token | Predicted lemma | Expected lemma |
|---|---|---|
| lässt | lässt | lassen |
| erfolgte | erfolgt | erfolgen |
| Dispositionen | dispositione | Disposition |

### 4.2 POS_ERROR

The assigned part-of-speech tag is inconsistent with
the grammatical category of the token in context.

| Token | Predicted POS | Expected POS |
|---|---|---|
| Weinert | VERB | PROPN |
| routinierte | VERB | ADJ |
| bewusst | VERB | ADJ |

### 4.3 CAPITALIZATION_ERROR

The predicted lemma differs from the project-specific
reference form exclusively in capitalization.

Nominalized forms retain their initial capital letter
under the annotation conventions of this project.

| Token | Predicted lemma | Expected lemma |
|---|---|---|
| Lernen | lernen | Lernen |
| Handeln | handeln | Handeln |
| Wissen | wissen | Wissen |

### 4.4 TOKENIZATION_ERROR

A token has been incorrectly segmented or merged during
text extraction, preprocessing or tokenization.

Example:

- Observed form: Bun- desinstitut
- Expected form: Bundesinstitut

### 4.5 FOREIGN_LANGUAGE

The token belongs to foreign-language material outside
the scope of the German linguistic evaluation.

Examples include English abstracts, bibliographic titles
and publication notices.

### 4.6 PUNCTUATION

The candidate represents punctuation or a non-lexical
character outside the scope of lexical evaluation.

### 4.7 FALSE_POSITIVE

The automated quality-control rule flags an annotation
that is acceptable under the established guidelines.

### 4.8 UNCERTAIN

The available context or linguistic evidence is
insufficient to determine a reliable correction.

## 5. Annotation Procedure

Each candidate is evaluated using the following procedure:

1. Inspect the original token and sentence context.
2. Determine whether the token falls within the evaluation scope.
3. Check token boundaries and extraction quality.
4. Evaluate the assigned part-of-speech tag.
5. Evaluate the predicted lemma.
6. Assign a primary error category.
7. Record a correction where applicable.
8. Document additional observations when necessary.

## 6. Multiple Errors

When multiple inconsistencies occur within a single
token, one primary error category is assigned according
to the following priority:

1. TOKENIZATION_ERROR
2. POS_ERROR
3. LEMMA_ERROR
4. CAPITALIZATION_ERROR

Secondary inconsistencies are documented in the
comment field where relevant.

This convention prevents double-counting individual
token occurrences in the statistical analysis.

## 7. Nominalization

German nominalizations require particular attention
because their surface forms may correspond to verbs,
adjectives or participles.

The following conventions apply:

- Nominalized infinitives retain noun capitalization.
- Nominalized participles retain their nominal status.
- Adjectival uses are distinguished from verbal uses
  through contextual analysis.
- Sentence-initial capitalization alone is insufficient
  evidence of nominalization.

Examples:

| Expression | Target token | Reference form | POS |
|---|---|---|---|
| das Lernen | Lernen | Lernen | NOUN |
| wir lernen | lernen | lernen | VERB |
| die Studierenden | Studierenden | Studierende | NOUN |
| routinierte Zuschreibung | routinierte | routiniert | ADJ |

These conventions reflect the analytical objectives
of the project. Alternative annotation frameworks
may adopt different lemma representations.

## 8. Evaluation Scope and Limitations

The evaluation is exploratory and based on a stratified
sample of automatically flagged candidates.

Foreign-language material and punctuation are recorded
separately and excluded from the calculation of German
lexical annotation issue proportions.

The observed distribution cannot be interpreted as
an estimate of overall model accuracy.

Initial annotation was performed manually, followed
by AI-assisted secondary review. The guidelines were
refined during this process.

Independent inter-annotator agreement was not assessed.