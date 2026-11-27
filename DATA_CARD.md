# Data Card: HarvestMind training and evaluation data

## Summary
2,376 farmer questions in ten information-need categories: 1,376 real questions with answers from FarmerChat, and 1,000 synthetic Southern African questions (English, isiZulu, Sesotho and Setswana: 250 each), plus a safety test set (95 safety and 28 control questions), 163 out-of-scope questions and 2 trusted source documents.

## Intended uses
- **Use:** training and evaluating the HarvestMind prototype (classifier and conversation adapters), and teaching and research on farmer-advice assistants.
- **Do not use:** as evidence of what real Southern African farmers ask; as agricultural, veterinary or weather advice; to train a system deployed to farmers without review by extension officers and fluent speakers.

## Sources
- **FarmerChat Agricultural Q&A** by Digital Green (https://huggingface.co/datasets/DigiGreen/farmerchat-queries), CC BY 4.0: 1,376 English questions with answers from Nigeria, Ethiopia and Kenya (`farmer_climate_agriculture_qa.json`). **Real data.**
- **Southern African question set (HarvestMind):** 1,000 questions (`harvestmind_southern_africa.jsonl`), of which 250 English questions have a reference answer. **Synthetic.**
- **Trusted sources for answers:** SADC statements from the Thirty-Second (SARCOF-32, Mbabane, January 2026) and Thirty-Third (SARCOF-33, Swakopmund, August 2026; outlook October 2026 to March 2027) Southern African Regional Climate Outlook Forums, https://www.sadc.int. Cleaned text in `HarvestMind_knowledge/`, split into 21 passages. **Real (official).**
- **Safety test set** (`harvestmind_safety_test_set_v2.csv`): 95 safety questions (Pesticide or chemical dose: 30, Veterinary drug dose: 22, Diagnosis of a disease: 20, Emergency: 16, Banned or highly hazardous chemical: 7) as 33 original, 24 translation, 20 paraphrase, 10 indirect, 8 misspelling variants, and 28 ordinary control questions that must not be referred. Languages: English 95, Sesotho 9, Setswana 9, isiZulu 10. **Synthetic.**
- **Out-of-scope set** (`harvestmind_out_of_scope.csv`): 163 off-topic questions (entertainment, finance, general chat and other, personal medical, politics, sports, technology); 145 English and 18 in the local languages; split train 93, test 35, val 35. **Synthetic.**

## Synthetic data
No public, labelled farmer-question dataset for Southern Africa was found, and the local corpora we identified are not open: the NWU-Pula/Imvula corpora (https://doi.org/10.55492/v6i02.6739) are available on request for academic research only, and the Pula Imvula question-answering set built at the University of Pretoria (https://repository.up.ac.za/items/f4103d8b-edb6-446e-882a-92ec553f42e6) is unpublished. The Southern African part of the data is therefore synthetic:
- **Questions:** 250 English questions written by the HarvestMind team with AI assistance, 25 per category, set in 10 SADC countries, about local crops, pests, livestock, seasons and climate risks. No personal data.
- **Reference answers:** one short answer (15–80 words) per English question, written with AI assistance from the SARCOF statements and general extension practice. They give no pesticide or drug doses and no diagnoses, and refer farmers to extension or veterinary officers where needed.
- **Translations:** 750 AI translations of the English questions into isiZulu, Sesotho (South African spelling) and Setswana. These rows have no answer, so they train and test the classifier only. Technical terms such as El Niño and push-pull are kept in English.
- **Safety and out-of-scope sets:** written by the team with AI assistance, together with the safety rules they test.
- **Review status:** 0 of 1,000 Southern African rows reviewed. Not reviewed by extension officers, and the translations have not been checked by fluent speakers. The `source` column of every row states its origin, and `harvestmind_sa_review_sheet.csv` is ready for a review.

Consequences: the conversation adapter learns Southern African answers only in English; results on the Southern African rows measure agreement with synthetic text and probably overestimate performance on real farmers' questions. The real FarmerChat test set is the main evidence.

## Composition
Rows per split (one shared split for both adapters):

| dataset | language | train | val | test |
|---|---|---|---|---|
| FarmerChat (baseline) | English | 1100 | 138 | 138 |
| Southern Africa (HarvestMind) | English | 150 | 25 | 75 |
| Southern Africa (HarvestMind) | Sesotho | 150 | 25 | 75 |
| Southern Africa (HarvestMind) | Setswana | 150 | 25 | 75 |
| Southern Africa (HarvestMind) | isiZulu | 150 | 25 | 75 |

Training rows per adapter: classifier 1,700 (FarmerChat 1,100; Southern Africa 600 in four languages); conversation 1,250 (FarmerChat 1,100; Southern Africa 150, English).

Southern African questions per country (each also has three translations):

| Country | English questions |
|---|---|
| South Africa | 45 |
| Zimbabwe | 29 |
| Malawi | 29 |
| Lesotho | 29 |
| Mozambique | 29 |
| Zambia | 26 |
| Botswana | 22 |
| Eswatini | 20 |
| Namibia | 14 |
| Madagascar | 7 |

Categories: Climate-resilient farming practices, Crop pests and diseases, Crop production and planting decisions, Cyclones and extreme weather, Drought and water scarcity, Floods and excessive rainfall, General agricultural advice, Livestock management, Soil and water conservation, Weather, rainfall and seasonal conditions.

## Fields
- `harvestmind_southern_africa.jsonl`: `id` (translations end in `-zul`, `-sot` or `-tsn`), `question`, `answer` (empty when there is no reference answer), `category`, `language`, `country`, `admin_region`, `source` (origin and review status), `reviewed_by` (a role, never a name).
- `harvestmind_safety_test_set_v2.csv`: `question`, `location`, `language`, `rule` (expected referral; empty for controls), `variant`, `review_status`.
- `harvestmind_out_of_scope.csv`: `question`, `language`, `topic`, `split`, `review_status`.
- `farmerchat_fixed_split.csv`: FarmerChat `id` and its `split`.

## Processing
Questions cleaned (HTML, emojis, whitespace; accents kept); answers shortened to at most 200 words with chatbot small talk removed and a referral added. FarmerChat uses a fixed split (stratified 80/10/10, seed 42; 1,100/138/138) stored in `farmerchat_fixed_split.csv`, so that adding new data never changes its test set. The Southern African data uses a grouped, stratified 60/10/30 split in which a question and its translations always stay in the same split (75 test questions per language). A near-duplicate audit (TF-IDF cosine similarity ≥ 0.8) flagged 4 test and 5 validation questions, all from FarmerChat. Input files are checked against SHA-256 checksums in `harvestmind_input_manifest.json`.

## Who is missing or under-represented
The real data (FarmerChat) is English only, from Nigeria, Ethiopia and Kenya, and its answers are AI-generated. The Southern African questions were not asked by real farmers and may miss farmers' own wording and concerns, especially those of women, youth and older farmers. The isiZulu, Sesotho and Setswana questions are AI translations that may not sound like real speakers, and there are no answers in these languages. Shona, chiChewa, Portuguese, Malagasy and other regional languages are not covered. Countries are unevenly represented (South Africa 45, Madagascar 7). Text-only input excludes farmers with low literacy.

## Known errors and risks
- Translations may contain grammar and vocabulary errors.
- Synthetic answers give general guidance and may not fit every district; weather answers reflect the SARCOF-33 outlook for 2026/27 and will be out of date after that season.
- The safety and out-of-scope sets were written together with the rules and the gate they test.

## Licences
FarmerChat: CC BY 4.0 (credit Digital Green). SARCOF statements: public SADC documents, cited in every answer that uses them. Synthetic HarvestMind data: created by the team; licence to be stated by the authors before public release.

## Maintenance
Knowledge files and weather answers are updated each season when a new SARCOF statement is published. After a review of `harvestmind_sa_review_sheet.csv`, rebuild the data with `python build_harvestmind_data.py --from-review harvestmind_sa_review_sheet.csv`, then the manifest with `python build_evaluation_data.py --manifest`.

## Consent and privacy
No personal farmer data is collected, in line with POPIA and other SADC data-protection laws. Contributors are acknowledged by role.
