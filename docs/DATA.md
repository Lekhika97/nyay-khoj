# Data

## Sources

| Source | Content | Licence | How we get it |
|---|---|---|---|
| **Indian Supreme Court Judgments** (AWS Open Data, Dattam Labs) | Supreme Court judgments (English) and the court's official translations into 16+ Indian languages, plus metadata (title, parties, citation, date, outcome) | **CC-BY-4.0** | public S3 bucket `indian-supreme-court-judgments`, no account needed (`src/download_sc.py`) |
| **HLDC — Hindi Legal Documents Corpus** (Kapoor et al., Findings of ACL 2022), bail subset via the **IL-TUR** benchmark | Original Hindi bail orders from Uttar Pradesh district courts, with facts and arguments, the judge's opinion, district, and outcome label. Personal names are masked as `<नाम>` | **CC-BY-NC 4.0**, non-commercial research use | gated dataset `Exploration-Lab/IL-TUR` on Hugging Face; needs an access request and a read token (`src/ingest_hldc.py`) |

**Legal basis:** judgment texts may be reproduced under Section 52(1)(q) of the Copyright Act, 1957. We use the courts' own PDFs, not publisher-edited headnotes. The Supreme Court's regional versions are for understanding; the English judgment is authoritative.

## What is in the index

Full build, 17 Dec 2026. 2,622 documents covering 1,414 distinct judgments and orders:

| Language | Supreme Court documents | HLDC district court orders |
|---|---|---|
| English | 914 | — |
| Hindi | 498 | 500 |
| Telugu | 185 | — |
| Marathi | 130 | — |
| Punjabi | 99 | — |
| Tamil | 94 | — |
| Gujarati | 91 | — |
| Malayalam | 82 | — |
| Bengali | 14 | — |
| Odia | 14 | — |
| Kannada | 1 | — |
| **Total** | **2122** | **500** |

**Supreme Court part:**
- 2023 judgments: regional versions sampled per language, plus their English versions, plus 300 extra English judgments as distractors.
- Extra Tamil from 2022.
- 2,167 PDFs processed; 30 dropped for garbled text extraction (Telugu 15, Kannada 7, Tamil 4, Hindi 2, Odia 1, Punjabi 1).

**HLDC part:** 500 bail orders, 50 from each of 10 Uttar Pradesh districts (Azamgarh, Bagpat, Banda, Basti, Bijnor, Deoria, Farrukhabad, Jalaun, Kannauj, Sonbhadra). Half are granted and half rejected.

## Processing

See [HOW_IT_WORKS.md](HOW_IT_WORKS.md) §2–3. In short:
- **Supreme Court PDFs:** text extraction, noise and disclaimer removal, vowel-sign repair, header/headnote split, then a ~256-token summary per document.
- **Quality control:** documents whose text is in the wrong script (garbled extraction) are dropped: 30 of 2,167 PDFs in the full build.
- **HLDC:** balanced sample by district × outcome; the summary is the start of the facts and arguments.

## More languages available (not yet indexed)

- **More Supreme Court languages:** the same open Supreme Court dataset also contains judgments in **Nepali, Assamese, Konkani, Urdu and Santali**. The dataset's `SAN` code is **Santali** (Ol Chiki script), not Sanskrit; `src/config.py` maps it correctly. Indexing these would add about 256 documents for about 7 credits.
- **Manipuri:** the Manipur High Court publishes about 56 translated judgments in Manipuri (Roman script).
- **The remaining scheduled languages** (Bodo, Dogri, Kashmiri, Maithili, Sindhi, Sanskrit) have no published judgments. The Constitution is available in each (Legislative Department), and COIL-D (Bhashini) has legal sentence data for most.

## Known data issues

- **Translations, not originals:** Supreme Court regional documents are translations (SUVAS programme). Some, especially Telugu and Gujarati, translate the full judgment rather than the reported headnote, so their summaries cover the opening facts rather than the legal summary.
- **No OCR:** scanned PDFs are skipped.
- **HLDC coverage:** only bail orders, only Uttar Pradesh, 2019–2021, with names masked.

## Credits

- **Supreme Court data:** Dattam Labs, *Indian Supreme Court Judgments* (AWS Open Data Registry), CC-BY-4.0.
- **HLDC:** A. Kapoor, M. Dhawan, A. Goel, T.H. Arjun, V. Agrawal, A. Agrawal, A. Bhattacharya, P. Kumaraguru, A. Modi. *HLDC: Hindi Legal Documents Corpus.* Findings of ACL 2022. CC-BY-NC 4.0.
- **IL-TUR benchmark:** Exploration Lab, IIT Kanpur.
