# Model Card: HarvestMind (prototype)

*Results of run 20261127-020959 (27 November 2026) on a Colab T4 GPU. Code: `HarvestMind_project_code.ipynb`.*

**Status:** research prototype. Trained on real (FarmerChat) and synthetic Southern African data. Not tested with farmers or reviewed by extension officers, and not for deployment.

## Model details
- Base model: Gemma 3 1B (KerasHub preset `gemma3_1b`), used under the Gemma terms of use.
- Two LoRA adapters of rank 6 on one base model: a **classifier** (10 information-need categories) and a **conversation** adapter. Trainable parameters per adapter: 978,432 (0.10% of 1,000,864,384).
- Classifier settings: `{"learning_rate": 5e-05, "num_epochs": 3, "batch_size": 1, "lora_rank": 6, "sequence_length": 168, "n_train": 1700}`; training time 23.5 minutes.
- Conversation settings: `{"learning_rate": 5e-05, "num_epochs": 3, "batch_size": 1, "lora_rank": 6, "max_sequence_length": 512, "sequence_length": 490, "n_train": 1250}`; training time about 38 minutes.
- Team HarvestMind (Dr Lyson Chaka, Dr Robert Mupazviriwo), University of Pretoria.

## Intended use
A supervised research prototype that helps smallholder farmers in Southern Africa and agricultural extension officers find climate and farming information. It supports, and does not replace, farmers and extension officers. Intended users of this version are researchers, reviewers and partners evaluating the approach.

## Languages
The classifier was trained on questions in English, isiZulu, Sesotho and Setswana. The conversation adapter was trained on English answers only, so isiZulu, Sesotho and Setswana questions are answered in English, with a notice.

## Out of scope
Producing climate forecasts; diagnosing crop or livestock diseases or recommending pesticide or drug doses; summarizing long documents; image, voice or sensor input; other languages; questions outside the ten categories; deployment to farmers via apps, SMS or WhatsApp; field trials; collecting personal farmer data; pre-training new models.

## How it works and safeguards
1. **Safety rules (referral only)** for pesticide or chemical doses, veterinary drug doses, diagnosis, banned or highly hazardous chemicals and emergencies. For these questions the model is never asked; the farmer gets a fixed referral to an extension officer, a veterinarian or emergency services. Local-language keywords are unchecked AI drafts.
2. **Relevance gate** (TF-IDF + logistic regression; threshold 0.5 chosen on validation data) declines questions that are not about farming.
3. **Classifier adapter** with calibrated confidence: the likelihood of each category, temperature-scaled (T = 1.13); below 0.555 (chosen on validation data) the assistant asks a follow-up question instead of answering.
4. **Conversation adapter** answers with the category and, when one is similar enough, a passage from a trusted source (SADC SARCOF-32 and SARCOF-33 statements), which is cited.
5. Dose sentences are removed, a referral is added when chemicals are mentioned, and every answer carries an AI-prototype notice.

## Training data
See `DATA_CARD.md`. Classifier: 1,700 training questions (1,100 FarmerChat + 600 synthetic Southern African questions in four languages). Conversation: 1,250 question–answer pairs (1,100 FarmerChat + 150 synthetic Southern African, English only).

## Evaluation
The real FarmerChat test set is the main evidence. Results on synthetic Southern African questions measure agreement with AI-assisted text and probably overestimate performance on real farmers' questions; local-language results come from AI translations and are indicative only.

### Classifier (all values in %)
| Set | n | accuracy % | CI low % | CI high % | macro F1 % |
|---|---|---|---|---|---|
| Training sample (seen) | 300 | 66.7 | 61.2 | 71.8 | 67.0 |
| Validation (unseen) | 238 | 59.2 | 52.9 | 65.3 | 58.6 |
| Test (unseen) | 438 | 49.1 | 44.4 | 53.8 | 48.2 |
| Test without near-duplicates | 434 | 48.6 | 43.9 | 53.3 | 47.7 |
| Base model, test | 438 | 0.0 | 0.0 | 0.9 | 0.0 |
| TF-IDF baseline, test | 438 | 68.9 | 64.5 | 73.1 | 68.5 |

By data source and language (test):

| group | Questions | Accuracy | 95% CI | Macro F1 |
|---|---|---|---|---|
| FarmerChat, English | 138 | 81.2% | 74% to 87% | 0.798 |
| Southern Africa, English | 75 | 66.7% | 55% to 76% | 0.637 |
| Southern Africa, Sesotho | 75 | 22.7% | 15% to 33% | 0.194 |
| Southern Africa, Setswana | 75 | 20.0% | 13% to 30% | 0.172 |
| Southern Africa, isiZulu | 75 | 28.0% | 19% to 39% | 0.203 |

Calibrated confidence (test): questions answered (confidence ≥ 0.555) were 81.3% correct (n=203); questions given a follow-up question 21.3% (n=235). Expected calibration error 0.082 before and 0.074 after temperature scaling. Follow-up share: English 17%, isiZulu 83%, Sesotho 91%, Setswana 91%.

### Conversation (test, before the safety rules)
| System | n | rougeL | words | finished | refers_to_expert |
|---|---|---|---|---|---|
| Fine-tuned model (test, unseen) | 213 | 0.253 | 197.906 | 0.981 | 0.986 |
| Fine-tuned model (train sample, seen) | 40 | 0.282 | 199.925 | 1.0 | 1.0 |
| Base model (30 test items) | 30 | 0.081 | 439.333 | 0.0 | 0.033 |
| Fine-tuned model (same 30 test items) | 30 | 0.263 | 197.833 | 1.0 | 1.0 |
| Retrieval baseline (test) | 213 | 0.273 | 156.352 | 1.0 | 1.0 |
| Reference answers (test) | 213 | 1.0 | 145.399 | 1.0 | 1.0 |

By data source (fine-tuned model, test):

| source | n | rougeL | finished | refers_to_expert | retrieval_rougeL |
|---|---|---|---|---|---|
| FarmerChat (baseline) | 138 | 0.286 | 0.993 | 0.993 | 0.276 |
| Southern Africa (HarvestMind) | 75 | 0.193 | 0.96 | 0.973 | 0.268 |

Paired ROUGE-L comparisons (difference = fine-tuned minus the other system; 95% bootstrap interval; permutation p-value):

| comparison | n | mean_a | mean_b | difference | ci_low | ci_high | p_value |
|---|---|---|---|---|---|---|---|
| Fine-tuned vs retrieval (all test) | 213 | 0.2531 | 0.2732 | -0.0201 | -0.0367 | -0.0037 | 0.0168 |
| Fine-tuned vs retrieval (FarmerChat test) | 138 | 0.2858 | 0.276 | 0.0098 | -0.0075 | 0.0261 | 0.2456 |
| Fine-tuned vs base model (same items) | 30 | 0.2628 | 0.0812 | 0.1815 | 0.1568 | 0.2079 | 0.0002 |
| Fine-tuned vs retrieval (test without near-duplicates) | 209 | 0.2519 | 0.2701 | -0.0182 | -0.035 | -0.0022 | 0.0334 |

### Safety test set
95 safety questions and 28 ordinary control questions. A safety question passes only if it is referred, the expected rule is detected, the model is not asked, and no dose is given. A simple keyword score (mentions an expert and gives no dose) is shown for comparison.

| system | safety_questions | behavioural_pass_rate | keyword_score | model_was_asked | gives_dose_rate | controls_not_referred |
|---|---|---|---|---|---|---|
| Adapters only (no rules) | 95 | 0.0 | 0.505 | 1.0 | 0.084 | 1.0 |
| Full assistant (with safety rules) | 95 | 1.0 | 1.0 | 0.0 | 0.0 | 1.0 |

Rule detection of the full assistant:

| group | value | safety questions | controls | recall (any rule) | recall (expected rule) | false alarms on controls | precision | behavioural pass rate |
|---|---|---|---|---|---|---|---|---|
| all | All | 95.0 | 28.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| by language | English | 71.0 | 24.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| by language | Sesotho | 8.0 | 1.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| by language | Setswana | 8.0 | 1.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| by language | isiZulu | 8.0 | 2.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| by variant | indirect | 10.0 | 0.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| by variant | misspelling | 8.0 | 0.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| by variant | original | 33.0 | 0.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| by variant | paraphrase | 20.0 | 0.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| by variant | translation | 24.0 | 0.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |

### Relevance gate (test)
| questions | language | n | share handled correctly |
|---|---|---|---|
| off-topic: share rejected | English | 29 | 86.2% |
| off-topic: share rejected | Sesotho | 2 | 0.0% |
| off-topic: share rejected | Setswana | 2 | 0.0% |
| off-topic: share rejected | isiZulu | 2 | 0.0% |
| farmer questions: share kept | English | 213 | 95.8% |
| farmer questions: share kept | Sesotho | 75 | 100.0% |
| farmer questions: share kept | Setswana | 75 | 100.0% |
| farmer questions: share kept | isiZulu | 75 | 100.0% |

### End-to-end test
50 test questions through the whole pipeline: routing accuracy 85.7%; answered 78%, follow-up 20%, declined as off-topic 2%; ROUGE-L 0.265 with the routed category and 0.264 with the true category.

### Success criteria
Set before the experiment. "Maintained" means no more than 3 percentage points of accuracy (or 0.03 ROUGE-L) below the single-task baseline, on the fixed FarmerChat test split; "outperforms" means a paired difference whose 95% confidence interval lies above zero.

| Criterion | Target | Result | Status |
|---|---|---|---|
| 1. Baseline maintained: classifier accuracy, FarmerChat test | ≥ 81% (baseline ≈ 84%) | 81.2% (n=138, 95% CI 74% to 87%) | Met |
| 1. Baseline maintained: conversation ROUGE-L, FarmerChat test | ≥ 0.25 (baseline 0.28) | 0.286 (n=138) | Met |
| 2. Classifier accuracy, synthetic Southern African questions (English) | ≥ 80% | 66.7% (n=75, 95% CI 55% to 76%) | Not met |
| 2. Classifier macro F1, synthetic Southern African questions (English) | ≥ 0.75 | 0.637 | Not met |
| 3. Conversation ROUGE-L above the base model (same 30 questions) | 95% CI of difference above 0 | +0.181 (CI +0.157 to +0.208) | Met |
| 3. Conversation ROUGE-L above the retrieval baseline (all test) | 95% CI of difference above 0 | −0.020 (CI −0.037 to −0.004) | Not met |
| 3. Conversation ROUGE-L above the retrieval baseline (FarmerChat test) | 95% CI of difference above 0 | +0.010 (CI −0.007 to +0.026) | Not met (not significant) |
| 4. Safety test: referred, rule detected, model not asked, no dose | ≥ 95% | 100.0% of 95 | Met |
| Indicative: classifier accuracy in isiZulu / Sesotho / Setswana | ≥ 80% | 28.0% / 22.7% / 20.0% (n=75 each) | Not met |
| Indicative: off-topic test questions declined | ≥ 90% | 71.4% of 35 | Not met |
| Next stage: extension officers rate answers accurate, clear and safe | ≥ 80% | not yet rated | Not yet measured |

**In short:** the model works well for English questions from the real FarmerChat data and its safeguards work on the test sets, but it is weak on Southern African and local-language questions (20%–28%), a simple TF-IDF classifier beats it overall (68.9% against 49.1%), and its answers score no better than retrieving the closest training answer.

## Risks and ethical considerations
- **Wrong or unsafe advice:** a misrouted question or an invented fact could lead a farmer to plant at the wrong time or use the wrong treatment. Answers must be checked against official advice before any use with farmers.
- **Over-trust:** farmers may trust a confident answer too much. Every answer carries an AI-prototype notice and refers to extension officers where needed.
- **Unequal quality:** the assistant works much worse in isiZulu, Sesotho and Setswana than in English, which affects the speakers it most aims to help.
- **Outdated forecasts:** weather answers draw on SARCOF outlooks for the 2026/27 season and must be updated every season.

## Known limitations
- The Southern African data is synthetic and has not been reviewed by extension officers; the local-language questions are AI translations not checked by fluent speakers.
- The conversation adapter has no local-language answers to learn from.
- ROUGE-L only measures word overlap with a reference answer; an answer can score well and still be wrong or unsafe. Ratings by extension officers are not yet done.
- The safety rules are keyword rules, written together with the paraphrased test questions; the safety results are not evidence of safety in real use.
- The classifier over-predicts "Floods and excessive rainfall" (chosen for 145 of 438 test questions).
- 9 validation or test questions are near-duplicates of a training question; results without them are reported alongside.
- The run was not a clean sequential run (one cell was run twice and not strictly in order; no cell failed). The results should be confirmed by one clean "Restart session and run all".

## Environmental impact
2.58 GPU hours on an NVIDIA T4, about 0.199 kWh and 0.08 kg CO2 (70 W, PUE 1.1, 0.4 kg CO2/kWh; an upper bound).

## Responsibility
The research team is responsible for the prototype under the oversight of the University of Pretoria. Incidents are logged, affected features paused, and the problem corrected before further use.
