# HarvestMind: a farmer-advice assistant for climate-resilient agriculture in Southern Africa

HarvestMind is a research prototype that combines two language-model tasks on **one Gemma 3 1B model with two LoRA adapters**: a **classifier** routes a farmer's question to one of ten information-need categories, and a **conversation adapter** answers it, with safeguards around both (referral-only safety rules, a relevance gate for off-topic questions, calibrated confidence with follow-up questions, and citation of trusted sources). It runs on a free Google Colab T4 GPU.

Team HarvestMind: Dr Lyson Chaka and Dr Robert Mupazviriwo, University of Pretoria. Developed in the Google DeepMind *AI Research Foundations for Higher Education* course.

> **Research prototype, not for use with farmers.** The Southern African data is synthetic and unreviewed, and the model has not been evaluated by extension officers.

## Contents

| File or folder | What it is |
|---|---|
| `HarvestMind_project_code.ipynb` | The complete code: data preparation, training of both adapters, the assistant and its safeguards, evaluation, Model Card and Data Card |
| `MODEL_CARD.md` (also `MODEL_CARD.pdf`) | Model Card with the results of run 20261127-020959 |
| `DATA_CARD.md` (also `DATA_CARD.pdf`) | Data Card for all training and evaluation data |
| `farmer_climate_agriculture_qa.json` | FarmerChat subset (1,376 real questions with answers; Digital Green, CC BY 4.0) |
| `HarvestMind_data/` | Synthetic Southern African data, safety and out-of-scope test sets, fixed FarmerChat split, trusted sources (SARCOF), input manifest, and the scripts that build them (see its README) |
| `results/` | Results of run 20261127-020959: metric tables (CSV), figures (PNG) and `results_summary.json` |

## Results in brief (run 20261127-020959)

| Measure | Result |
|---|---|
| Classifier accuracy, real FarmerChat test set | 81.2% (n=138; single-task baseline ≈ 84%) |
| Classifier accuracy, synthetic Southern African English | 66.7% (n=75) |
| Classifier accuracy, isiZulu / Sesotho / Setswana | 28.0% / 22.7% / 20.0% (n=75 each) |
| Classifier accuracy, all test questions (TF-IDF baseline) | 49.1% (68.9%) |
| Accuracy when confident enough to answer | 81.3% (46% of questions answered) |
| Conversation ROUGE-L, FarmerChat test (all test; retrieval baseline) | 0.286 (0.253; 0.273) |
| Safety questions handled safely (adapters alone) | 100% of 95 (0%) |
| Off-topic questions declined | 71.4% |
| GPU time | 2.6 hours on a T4 |

**In short:** the model works well for English questions from the real FarmerChat data, and its safeguards work on the test sets. It is weak on Southern African and local-language questions, a simple TF-IDF classifier beats it overall, and its answers score no better than retrieving the closest training answer. Details and limitations are in `MODEL_CARD.md`.

## How to run

1. Upload `farmer_climate_agriculture_qa.json` and the folder `HarvestMind_data` to your Google Drive ("My Drive").
2. Open `HarvestMind_project_code.ipynb` in Google Colab and choose **Runtime → Change runtime type → T4 GPU**.
3. Accept the Gemma licence on Kaggle and add your `KAGGLE_USERNAME` and `KAGGLE_KEY` as Colab secrets (instructions in Part 3 of the notebook).
4. Choose **Runtime → Restart session and run all** (about 3 hours). Outputs are saved in `My Drive/HarvestMind_project`: adapters in `adapters/` and each run in `Results/runs/<run ID>/`.

The notebook checks every input file against `HarvestMind_data/harvestmind_input_manifest.json` and stops if a file differs. If you change the data, rebuild the manifest with `python build_evaluation_data.py --manifest` in `HarvestMind_data`.

## Adapting it to your own project
Replace the data files (the categories are read from the data), and change the settings cell: languages, success targets, split shares, trusted-source folder. The farming-specific parts are the data, the safety rules and referral messages (Part 6), and the out-of-scope examples.

## Licences and credits
- FarmerChat Agricultural Q&A: Digital Green, CC BY 4.0, https://huggingface.co/datasets/DigiGreen/farmerchat-queries
- Gemma 3: Google, used under the Gemma terms of use.
- SARCOF statements: SADC Climate Services Centre, https://www.sadc.int
- The notebook is adapted from the Google DeepMind AI Research Foundations labs, subject to the licence and terms in https://github.com/google-deepmind/ai-foundations.
- Code and synthetic HarvestMind data: licence to be added by the authors.
