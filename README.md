# PII NER Assignment Skeleton

This repo is a skeleton for a token-level NER model that tags PII in STT-style transcripts.

## Setup

```bash
pip install -r requirements.txt
```

## Train

```bash
python src/train.py \
  --model_name prajjwal1/bert-tiny \
  --train data/train.jsonl \
  --dev data/dev.jsonl \
  --out_dir out_bert_tiny
```

## Predict

```bash
python src/predict.py \
  --model_dir out_bert_tiny \
  --input data/dev.jsonl \
  --output out_bert_tiny/dev_pred.json
```

## Evaluate

```bash
python src/eval_span_f1.py \
  --gold data/dev.jsonl \
  --pred out_bert_tiny/dev_pred.json
```

## Measure latency

```bash
python src/measure_latency.py \
  --model_dir out_bert_tiny \
  --input data/dev.jsonl \
  --runs 50
```
