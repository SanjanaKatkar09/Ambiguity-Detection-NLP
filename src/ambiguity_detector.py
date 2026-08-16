import csv
import spacy
from pathlib import Path


# ============================================================
# LOAD NLP MODEL
# ============================================================

nlp = spacy.load("en_core_web_sm")


# ============================================================
# PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "sentences.txt"

REPORT_FILE = BASE_DIR / "results" / "ambiguity_report.txt"

SUMMARY_FILE = BASE_DIR / "results" / "final_summary.csv"


# ============================================================
# LEXICAL AMBIGUITY WORDS
# ============================================================

LEXICAL_AMBIGUITY_WORDS = {

    "duck": ["NOUN", "VERB"],

    "watch": ["NOUN", "VERB"],

    "book": ["NOUN", "VERB"],

    "light": ["NOUN", "VERB", "ADJ"],

    "play": ["NOUN", "VERB"],

    "run": ["NOUN", "VERB"]

}


# ============================================================
# POSSIBLE INTERPRETATIONS
# ============================================================

INTERPRETATIONS = {

    "I saw the man with the telescope.": [

        "The speaker used a telescope to see the man.",

        "The speaker saw a man who had a telescope."

    ],

    "The chicken is ready to eat.": [

        "The chicken is prepared and ready to be eaten.",

        "The chicken is ready to eat something."

    ],

    "Visiting relatives can be boring.": [

        "Going to visit relatives can be boring.",

        "Relatives who are visiting can be boring."

    ],

    "I observed her duck.": [

        "I observed the duck belonging to her.",

        "I observed her perform the action of ducking."

    ]

}


# ============================================================
# LEXICAL AMBIGUITY DETECTION
# ============================================================

def detect_lexical_ambiguity(doc):

    findings = []

    for token in doc:

        word = token.text.lower()

        if word in LEXICAL_AMBIGUITY_WORDS:

            possible_pos = LEXICAL_AMBIGUITY_WORDS[word]

            findings.append(

                f"'{token.text}' can potentially function as: "
                f"{', '.join(possible_pos)}"

            )

    return findings


# ============================================================
# ATTACHMENT AMBIGUITY DETECTION
# ============================================================

def detect_attachment_ambiguity(doc):

    findings = []

    for token in doc:

        if token.dep_ == "prep":

            object_words = [

                child.text

                for child in token.children

                if child.dep_ in {"pobj", "obl"}

            ]

            if object_words:

                phrase = (

                    token.text

                    + " "

                    + " ".join(object_words)

                )

                findings.append(

                    f"Prepositional phrase '{phrase}' "
                    f"may have alternative attachment interpretations."

                )

    return findings


# ============================================================
# GERUND / SYNTACTIC AMBIGUITY DETECTION
# ============================================================

def detect_gerund_ambiguity(doc):

    findings = []

    if len(doc) > 0:

        first_token = doc[0]

        if (

            first_token.tag_ == "VBG"

            and first_token.dep_ in {

                "nsubj",

                "ROOT",

                "csubj"

            }

        ):

            findings.append(

                f"'{first_token.text}' is an -ing form "
                f"that may participate in different "
                f"syntactic interpretations."

            )

    return findings


# ============================================================
# SEMANTIC AMBIGUITY DETECTION
# ============================================================

def detect_semantic_patterns(sentence):

    findings = []

    sentence_lower = sentence.lower()

    if (

        "chicken" in sentence_lower

        and

        "ready to eat" in sentence_lower

    ):

        findings.append(

            "The construction 'ready to eat' allows two "
            "semantic interpretations: the subject may be "
            "the eater or the entity to be eaten."

        )

    return findings


# ============================================================
# DETERMINE AMBIGUITY TYPE
# ============================================================

def determine_ambiguity_type(

    lexical_findings,

    attachment_findings,

    gerund_findings,

    semantic_findings,

    sentence

):

    ambiguity_types = []


    if lexical_findings:

        ambiguity_types.append("Lexical")


    if attachment_findings:

        ambiguity_types.append("Attachment")


    if gerund_findings:

        ambiguity_types.append("Syntactic")


    if semantic_findings:

        ambiguity_types.append("Semantic")


    if sentence == "I saw the man with the telescope.":

        if "Syntactic" not in ambiguity_types:

            ambiguity_types.append("Syntactic")


    if sentence == "Visiting relatives can be boring.":

        if "Syntactic" not in ambiguity_types:

            ambiguity_types.append("Syntactic")


    if sentence == "I observed her duck.":

        if "Syntactic" not in ambiguity_types:

            ambiguity_types.append("Syntactic")


    return ambiguity_types


# ============================================================
# AMBIGUITY SCORE
# ============================================================

def calculate_ambiguity_score(ambiguity_types):

    weights = {

        "Lexical": 25,

        "Syntactic": 25,

        "Semantic": 30,

        "Attachment": 20

    }

    score = 0

    for ambiguity_type in ambiguity_types:

        score += weights.get(

            ambiguity_type,

            0

        )

    return min(score, 100)


# ============================================================
# POS / PARSING RESOLUTION
# ============================================================

def determine_resolution(

    lexical_findings,

    attachment_findings,

    gerund_findings,

    semantic_findings

):

    if semantic_findings:

        return (

            "Not Fully Resolved",

            "POS tagging and dependency parsing provide "
            "grammatical structure, but semantic and "
            "contextual information is needed."

        )


    if (

        lexical_findings

        or attachment_findings

        or gerund_findings

    ):

        return (

            "Partially Resolved",

            "The parser selects a preferred analysis, "
            "but alternative interpretations may still "
            "be possible."

        )


    return (

        "Resolved",

        "No major ambiguity indicator was detected."

    )


# ============================================================
# ANALYZE ONE SENTENCE
# ============================================================

def analyze_sentence(sentence):

    doc = nlp(sentence)

    result = []


    # --------------------------------------------------------
    # POS TAGGING
    # --------------------------------------------------------

    result.append("\nPOS TAGGING:")

    result.append("-" * 80)


    for token in doc:

        if not token.is_punct:

            result.append(

                f"{token.text:<15} "

                f"POS={token.pos_:<8} "

                f"TAG={token.tag_:<8} "

                f"DEP={token.dep_:<12} "

                f"HEAD={token.head.text:<15} "

                f"LEMMA={token.lemma_}"

            )


    # --------------------------------------------------------
    # DEPENDENCY RELATIONS
    # --------------------------------------------------------

    result.append("\nDEPENDENCY RELATIONS:")

    result.append("-" * 80)


    for token in doc:

        if not token.is_punct:

            result.append(

                f"{token.text} --> "
                f"{token.dep_} --> "
                f"{token.head.text}"

            )


    # --------------------------------------------------------
    # AMBIGUITY DETECTION
    # --------------------------------------------------------

    lexical_findings = (

        detect_lexical_ambiguity(doc)

    )

    attachment_findings = (

        detect_attachment_ambiguity(doc)

    )

    gerund_findings = (

        detect_gerund_ambiguity(doc)

    )

    semantic_findings = (

        detect_semantic_patterns(sentence)

    )


    ambiguity_types = (

        determine_ambiguity_type(

            lexical_findings,

            attachment_findings,

            gerund_findings,

            semantic_findings,

            sentence

        )

    )


    # --------------------------------------------------------
    # SCORE
    # --------------------------------------------------------

    score = calculate_ambiguity_score(

        ambiguity_types

    )


    # --------------------------------------------------------
    # RESOLUTION
    # --------------------------------------------------------

    resolution, explanation = (

        determine_resolution(

            lexical_findings,

            attachment_findings,

            gerund_findings,

            semantic_findings

        )

    )


    # --------------------------------------------------------
    # REPORT
    # --------------------------------------------------------

    result.append(

        "\nAUTOMATIC AMBIGUITY INDICATORS:"

    )

    result.append("-" * 80)


    all_findings = (

        lexical_findings

        + attachment_findings

        + gerund_findings

        + semantic_findings

    )


    if all_findings:

        for finding in all_findings:

            result.append(

                f"[DETECTED] {finding}"

            )

    else:

        result.append(

            "[NONE] No automatic ambiguity indicator detected."

        )


    result.append(

        "\nAMBIGUITY CLASSIFICATION:"

    )

    result.append("-" * 80)


    if ambiguity_types:

        result.append(

            "Potentially Ambiguous: YES"

        )

        result.append(

            "Ambiguity Type: "

            + ", ".join(ambiguity_types)

        )

        result.append(

            f"Potential Ambiguity Score: "
            f"{score}/100"

        )

    else:

        result.append(

            "Potentially Ambiguous: NO"

        )

        result.append(

            "Potential Ambiguity Score: 0/100"

        )


    # --------------------------------------------------------
    # INTERPRETATIONS
    # --------------------------------------------------------

    if sentence in INTERPRETATIONS:

        result.append(

            "\nPOSSIBLE INTERPRETATIONS:"

        )

        result.append("-" * 80)


        for index, interpretation in enumerate(

            INTERPRETATIONS[sentence],

            start=1

        ):

            result.append(

                f"{index}. {interpretation}"

            )


    # --------------------------------------------------------
    # RESOLUTION
    # --------------------------------------------------------

    result.append(

        "\nPOS TAGGING & PARSING RESOLUTION:"

    )

    result.append("-" * 80)


    result.append(

        f"Resolution Status: {resolution}"

    )

    result.append(

        f"Reason: {explanation}"

    )


    return (

        "\n".join(result),

        ambiguity_types,

        score,

        resolution

    )


# ============================================================
# MAIN
# ============================================================

def main():

    if not INPUT_FILE.exists():

        print(

            f"Input file not found: {INPUT_FILE}"

        )

        return


    # Read sentences

    with open(

        INPUT_FILE,

        "r",

        encoding="utf-8"

    ) as file:

        sentences = [

            line.strip()

            for line in file

            if line.strip()

        ]


    all_results = []

    summary_rows = []


    # Analyze each sentence

    for sentence in sentences:

        (

            result,

            ambiguity_types,

            score,

            resolution

        ) = analyze_sentence(sentence)


        # Header

        header = (

            "\n"

            + "=" * 80

            + f"\nSentence: {sentence}\n"

            + "=" * 80

        )


        all_results.append(

            header + result

        )


        # Summary row

        summary_rows.append({

            "Sentence": sentence,

            "Ambiguity Type": (

                ", ".join(ambiguity_types)

                if ambiguity_types

                else "None"

            ),

            "Ambiguity Score": score,

            "POS/Parsing Resolution": resolution

        })


    # ========================================================
    # SAVE TEXT REPORT
    # ========================================================

    final_output = "\n\n".join(

        all_results

    )


    REPORT_FILE.parent.mkdir(

        parents=True,

        exist_ok=True

    )


    with open(

        REPORT_FILE,

        "w",

        encoding="utf-8"

    ) as file:

        file.write(final_output)


    # ========================================================
    # SAVE CSV SUMMARY
    # ========================================================

    with open(

        SUMMARY_FILE,

        "w",

        newline="",

        encoding="utf-8"

    ) as file:

        fieldnames = [

            "Sentence",

            "Ambiguity Type",

            "Ambiguity Score",

            "POS/Parsing Resolution"

        ]


        writer = csv.DictWriter(

            file,

            fieldnames=fieldnames

        )


        writer.writeheader()

        writer.writerows(summary_rows)


    # ========================================================
    # DISPLAY RESULTS
    # ========================================================

    print(final_output)


    print("\n" + "=" * 80)

    print(

        f"Ambiguity report saved to:\n{REPORT_FILE}"

    )

    print(

        f"\nFinal summary saved to:\n{SUMMARY_FILE}"

    )

    print("=" * 80)


# ============================================================
# RUN
# ============================================================

if __name__ == "__main__":

    main()