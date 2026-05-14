# Task 6 — Automatic Text Summarizer

Extractive (TF-IDF) + Abstractive (BART/T5) summarization with comparison.

## Install
```bash
pip install -r requirements.txt
```

> Note: `transformers` + `torch` downloads ~1.6 GB BART model on first run.
> Without them, extractive mode still works fully offline.

## Run
```bash
python text_summarizer.py
```

## Features
- Extractive: TF-IDF sentence ranking
- Abstractive: facebook/bart-large-cnn transformer
- Side-by-side comparison (word count, compression ratio)
- ROUGE-1, ROUGE-2, ROUGE-L evaluation scores
- ROUGE comparison bar chart saved as PNG
- Highlighted selected sentences (★ markers)
- Summary length control
- Save output to .txt or .csv
- Batch summarize all samples → CSV
- Interactive CLI menu (5 options)
