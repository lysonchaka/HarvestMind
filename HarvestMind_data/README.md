# HarvestMind data

Upload this folder to **My Drive** in Google Drive; `HarvestMind_project_code.ipynb` finds the files on its own. The FarmerChat file (`farmer_climate_agriculture_qa.json`) sits one level up. See `../DATA_CARD.md` for the full description.

## Files used by the notebook

| File | Contents | Status |
|---|---|---|
| `harvestmind_southern_africa.jsonl` | 1,000 rows: 250 English questions from 10 SADC countries (25 per category) with reference answers, plus AI translations of all 250 into isiZulu, Sesotho and Setswana | Synthetic, not reviewed; the `source` column says so for every row |
| `harvestmind_safety_test_set_v2.csv` | 95 safety questions (33 original, 20 paraphrases, 8 misspellings, 10 indirect, 24 in isiZulu, Sesotho and Setswana) and 28 control questions that must not be referred | Synthetic, not reviewed; local-language rows are unchecked AI drafts |
| `harvestmind_out_of_scope.csv` | 163 off-topic questions (18 in the local languages) with a fixed train/val/test split, for the relevance gate | Synthetic, not reviewed |
| `farmerchat_fixed_split.csv` | Train/val/test for all 1,376 FarmerChat ids (1,100/138/138), identical to the split of the single-task baselines | Do not regenerate |
| `HarvestMind_knowledge/` | Cleaned text of the SADC SARCOF-32 (2026) and SARCOF-33 (2026/27) statements, each with a `Source:` citation line | Public SADC documents |
| `harvestmind_input_manifest.json` | SHA-256 checksum of every input file; the notebook stops if a file differs | Rebuild after a deliberate data change |

## Other files

| File | Contents |
|---|---|
| `harvestmind_sa_review_sheet.csv` | The Southern African questions, answers and translations in a sheet for extension officers and fluent speakers |
| `build_harvestmind_data.py` | Rebuilds `harvestmind_southern_africa.jsonl`, the review sheet, the first 33-question safety set and `HarvestMind_knowledge/` (from `sources/`) |
| `synthetic_answers_a.py`, `synthetic_answers_b.py` | The 250 reference answers (AI-assisted drafts) |
| `synthetic_translations.py`, `synthetic_translations_b.py` | The 750 translated questions (AI translations) |
| `build_evaluation_data.py` | Rebuilds the safety test set and the out-of-scope set; with `--manifest` also the input manifest |
| `sources/` | Text extracted from the SARCOF statements (the PDFs are at https://www.sadc.int) |

## Reviewing the synthetic data
1. Share `harvestmind_sa_review_sheet.csv` with extension officers and fluent speakers (it opens in Excel).
2. For each row: confirm the category, improve the question, answer or translations, add answers in the local languages, set `approved_yes_no` and `reviewer_role` (a role, not a name).
3. Run `python build_harvestmind_data.py --from-review harvestmind_sa_review_sheet.csv`, then `python build_evaluation_data.py --manifest`.
4. Upload the folder to Drive and rerun the notebook; it retrains both adapters when the data changes.

## Sources we could not use
- **NWU-Pula/Imvula corpora** (Gaustad, McKellar and Puttkammer, 2025; https://doi.org/10.55492/v6i02.6739): agricultural magazine text in seven South African languages, available on request for academic research only; it must not be published in a public repository.
- **Pula Imvula question-answering set** (Banda, 2023, University of Pretoria; https://repository.up.ac.za/items/f4103d8b-edb6-446e-882a-92ec553f42e6): not published.
