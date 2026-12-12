# llm-grader-fuzzer

Property-based testing framework for auditing LLM evaluation graders against formatting perturbations, sign/decimal edge cases, and false positives/negatives.

## Problem
Automated evaluation graders decide whether prompts, models, or pipelines improve—yet buggy parsers or overly loose/strict rules can mark wrong answers right or reject valid answers (`10000` vs `10,000`, `-3` vs `3`, `1.8` vs `18`).

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest