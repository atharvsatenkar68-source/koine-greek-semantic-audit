# koine-greek-semantic-audit
Computational theology and lexical semantic drift audit of 1st century koine Greek manuscript [ Gospel of Mark]
# Koine Greek Semantic Audit & Literal Translation Pipeline (Gospel of Mark)

## Overview
A computational philology and textual-audit project examining semantic drift between 1st-century Koine Greek manuscripts (**SBL Greek New Testament / SBLGNT**) and traditional English translations. Using the Gospel of Mark (Chapters 1–16) as a primary corpus, this repository pairs an unsoftened, verse-by-verse literal translation with a Python lexical parser that tracks high-stakes Greek root terms and manuscript variants.

## Research Objective
Traditional translations frequently flatten distinct ancient Greek concepts into single target-language terms (e.g., merging *Gehenna*, *Hades*, and *Tartarus* into "Hell") or soften socio-legal terminology (e.g., rendering *doulos* as "servant" instead of "slave"). This project isolates primary root definitions directly inside the translated corpus to enable transparent, programmatic auditing of textual meaning.

## Methodology
1. **Primary Source Selection:** Extracted the critical Koine Greek text of Mark from the open-source [SBLGNT](https://sblgnt.com) edition.
2. **Constraint-Driven Translation:** Generated a literal modern English baseline preserving key Koine Greek lemmas in inline `[brackets]` and explicitly flagging textual variants absent from 4th-century uncial witnesses (*Codex Sinaiticus* and *Codex Vaticanus*, specifically Mark 16:9–20).
3. **Programmatic Lexical Audit (`audit.py`):** Built a zero-dependency Python regex and frequency-analysis script to extract inline Greek lemmas, compute distribution metrics, and export structured semantic-drift notes to `keyword_audit_summary.csv`.

## Key Lexical Findings

| Koine Greek Lemma | Literal Root Meaning | Common Translation Shift |
| :--- | :--- | :--- |
| **`apollymi`** | Total destruction, ruin, or abolition | Conflated with conscious torment rather than cessation |
| **`Gehenna`** | Valley of Hinnom (disposal site outside Jerusalem) | Rendered as subterranean "Hell" |
| **`doulos`** | Slave / Bondservant | Softened to "servant" |
| **`metanoia`** | Radical change of mind / Rethinking | Institutionalized as "repentance" |
| **`pistis` / `pisteuo`** | Trust, loyalty, or allegiance | Narrowed to passive intellectual belief |
| **`hamartia`** | Missing the mark / Error | Framed strictly as religious transgression |

## How to Run Locally
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd koine-greek-semantic-audit
   ```
2. Run the lexical audit script (requires Python 3.8+, no external dependencies):
   ```bash
   python audit.py
   ```
3. Inspect the terminal output or open `keyword_audit_summary.csv`.
4.
