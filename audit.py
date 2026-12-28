import re
import csv
from collections import Counter

INPUT_FILE = "Mark_Literal_Translation.md"
OUTPUT_CSV = "keyword_audit_summary.csv"

LEXICAL_NOTES = {
    "apollymi": ("Destroy / Abolish / Cease to exist", "Often softened or conflated with eternal torment"),
    "gehenna": ("Valley of Hinnom (disposal site)", "Translated as 'Hell', merging distinct Greek terms"),
    "doulos": ("Slave / Bondservant", "Frequently softened to 'servant' in English editions"),
    "pistis": ("Trust / Allegiance / Loyalty", "Rendered as abstract 'faith'"),
    "pisteuo": ("To trust / Give allegiance", "Rendered as passive intellectual 'belief'"),
    "metanoia": ("Radical change of mind / Rethinking", "Translated as 'repentance' (emotional remorse)"),
    "hamartia": ("Missing the mark / Error", "Loaded with institutional 'sin' connotations"),
    "daimonia": ("Spirit-entities", "Rendered as medieval 'demons'"),
    "euangelion": ("Royal proclamation / Good news", "Institutionalized as 'Gospel'"),
    "kyrios": ("Master / Lord / Authority", "Contextual title of authority"),
}

def run_semantic_audit():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        text = f.read()

    raw_tags = re.findall(r"\[([a-zA-Z\-]+)\]", text)
    normalized = [tag.lower().strip() for tag in raw_tags if len(tag) > 2]
    counts = Counter(normalized)

    print(f"{'Greek Term':<16} | {'Count':<6} | {'Literal Root Meaning'}")
    print("-" * 75)

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Greek_Root", "Frequency", "Literal_Root_Meaning", "Translation_Drift_Note"])

        for term, freq in counts.most_common():
            meaning, note = LEXICAL_NOTES.get(
                term, ("Contextual Koine Greek term", "Preserved for lexical transparency")
            )
            print(f"{term:<16} | {freq:<6} | {meaning}")
            writer.writerow([term, freq, meaning, note])

    print(f"\nAudit complete. Exported {len(counts)} unique Greek terms to {OUTPUT_CSV}.")

if __name__ == "__main__":
    run_semantic_audit()