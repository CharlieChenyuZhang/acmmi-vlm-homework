# MIT ACMMI Lab • Fine-tuning a vision-language model

How much can a better prompt do before a model needs training? In Homework 9, students compare the same four images under a baseline prompt, a revised prompt and a LoRA adapter for Qwen2.5-VL-3B-Instruct.

## How it works

[Open the lab](ACMMI_VLM_Homework.ipynb) in a notebook viewer first. A team assembles at least 20 examples. Each student sets aside four images before tuning and keeps the test questions fixed across all three conditions.

For each held-out image, record the reference, the three answers and the error that changed. The deliverable is this comparison. Saved notebook output is illustrative and GPU training can cost money.

## Offline check

```sh
python3 check_lab.py
```

## Results and limits

The notebook has 19 cells and six ordered stages from setup to post-training evaluation. The check reads the assignment without running its cells.
