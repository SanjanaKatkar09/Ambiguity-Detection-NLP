import spacy
from spacy import displacy
from pathlib import Path

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "sentences.txt"
OUTPUT_FILE = BASE_DIR / "results" / "dependency_trees.html"


def main():
    # Read sentences
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        sentences = [
            line.strip()
            for line in file
            if line.strip()
        ]

    # Process all sentences
    docs = [nlp(sentence) for sentence in sentences]

    # Generate dependency visualization
    html_parts = []

    html_parts.append("""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>NLP Ambiguity Detection - Dependency Trees</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                margin: 40px;
            }

            .sentence {
                margin-bottom: 60px;
                padding: 20px;
                border: 1px solid #ccc;
                border-radius: 10px;
            }

            h1 {
                text-align: center;
            }

            h2 {
                margin-bottom: 20px;
            }
        </style>
    </head>
    <body>
        <h1>Dependency Tree Analysis</h1>
    """)

    for index, doc in enumerate(docs, start=1):
        html_parts.append(
            f'<div class="sentence">'
            f'<h2>Sentence {index}: {doc.text}</h2>'
        )

        svg = displacy.render(
            doc,
            style="dep",
            jupyter=False,
            options={
                "compact": False,
                "distance": 100,
            }
        )

        html_parts.append(svg)
        html_parts.append("</div>")

    html_parts.append("""
    </body>
    </html>
    """)

    # Save HTML file
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(html_parts))

    print("=" * 70)
    print("Dependency visualization generated successfully.")
    print(f"Saved to: {OUTPUT_FILE}")
    print("=" * 70)


if __name__ == "__main__":
    main()