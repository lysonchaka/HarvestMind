# Results of run 20261127-020959

Results of `HarvestMind_project_code.ipynb` on a Colab T4 GPU (27 November 2026). The tables and figures were rebuilt from the outputs displayed in the executed notebook; per-question prediction files are not included. `MODEL_CARD.md` summarises them.

| File | Contents |
|---|---|
| `success_criteria.csv` | Success criteria and whether they were met |
| `cls_*.csv`, `cls_*.png` | Classifier: overall, per data source and language, per category, per country, confusion matrix, error kinds, confidence and calibration, training log |
| `conv_*.csv`, `conv_per_category_rougeL.png` | Conversation adapter: metrics, paired comparisons, per data source, category, language and country, training log |
| `safety_*.csv` | Safety test: summary and rule detection |
| `scope_gate_test.csv` | Relevance gate on the test set |
| `split_table.csv`, `test_per_category_language.csv`, `near_duplicates_summary.csv`, `input_file_check.csv` | Data checks |
| `harvestmind_experiment_log.csv` | Experiment log |
| `results_summary.json` | Headline numbers, settings, end-to-end test, environmental footprint and the run-integrity check |
