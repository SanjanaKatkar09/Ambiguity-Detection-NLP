# Ambiguity Detection in NLP

## Project Overview

This project demonstrates how Natural Language Processing (NLP) techniques can be used to identify and analyze ambiguity in English sentences.

The system uses spaCy to perform tokenization, Part-of-Speech (POS) tagging, lemmatization, and dependency parsing. It then applies linguistic rules to detect potential lexical, syntactic, semantic, and attachment ambiguities.

The project analyzes four example sentences:

1. "I saw the man with the telescope."
2. "The chicken is ready to eat."
3. "Visiting relatives can be boring."
4. "I observed her duck."

---

## Problem Statement

Natural language can contain sentences that have more than one possible interpretation. Such ambiguity can make it difficult for NLP systems to correctly understand the intended meaning.

The objective of this project is to detect potentially ambiguous sentences and identify the type of ambiguity involved.

---

## Objectives

- Identify lexical ambiguity.
- Identify syntactic ambiguity.
- Identify semantic ambiguity.
- Identify attachment ambiguity.
- Perform POS tagging.
- Perform dependency parsing.
- Generate possible interpretations.
- Analyze whether POS tagging and parsing can resolve ambiguity.
- Calculate a potential ambiguity score.
- Generate a structured summary of the results.

---

## Technologies Used

- Python 3.10
- spaCy
- English NLP model: `en_core_web_sm`
- CSV
- HTML
- Git and GitHub

---

## NLP Pipeline

```text
Input Sentences
       |
       v
spaCy NLP Pipeline
       |
       +-------------------+
       |                   |
       v                   v
  POS Tagging       Dependency Parsing
       |                   |
       +---------+---------+
                 |
                 v
       Ambiguity Detection
                 |
       +---------+---------+---------+
       |         |         |         |
       v         v         v         v
    Lexical  Syntactic Semantic Attachment
                 |
                 v
       Possible Interpretations
                 |
                 v
       POS/Parsing Resolution
                 |
                 v
        Ambiguity Score
                 |
                 v
       Final Results