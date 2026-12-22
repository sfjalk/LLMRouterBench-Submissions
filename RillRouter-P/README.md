# RillRouter-P

LLMRouterBench Performance track. Single-choice routing with the complete official pool of 20 models.

Models: cogito-v1-preview-llama-8B, DeepHermes-3-Llama-3-8B-Preview, DeepSeek-R1-0528-Qwen3-8B, DeepSeek-R1-Distill-Qwen-7B, Fin-R1, gemma-2-9b-it, glm-4-9b-chat, GLM-Z1-9B-0414, granite-3.3-8b-instruct, Intern-S1-mini, internlm3-8b-instruct, Llama-3.1-8B-Instruct, Llama-3.1-8B-UltraMedical, Llama-3.1-Nemotron-Nano-8B-v1, MiMo-7B-RL-0530, MiniCPM4.1-8B, NVIDIA-Nemotron-Nano-9B-v2, OpenThinker3-7B, Qwen3-8B, Qwen2.5-Coder-7B-Instruct

Datasets: aime, bbh, emorynlp, finqa, gpqa, humaneval, kandk, korbench, livecodebench, math500, mathbench, mbpp, medqa, meld, mmlupro

## Run details

We used frozen sentence-transformers/all-MiniLM-L6-v2 embeddings (256 tokens) and the official 70/30 within-dataset prompt splits for seeds 42, 999, 2024, 2025 and 3407. Each seed uses only its training outcomes for fitting. Query text and candidate availability are the only test-time inputs. We used this benchmark during development. Different prompts can share truncated input tokens.

The single configuration selects the available model with the highest quality estimate from similarity-weighted training outcomes. We kept all original IDs, including distinct IDs with identical prompt text in the same split. Held-out counts are 3,450, 3,450, 3,450, 3,448 and 3,449 (17,247 total). No training rows were excluded. The local Qwen2.5-Coder-7B-Instruct reference on HumanEval differed from the published table. We retained the unmodified records and request verification on official data.

## Rebuild

Use Python 3.12.6 on CPU with Git. Obtain the official bench-release.tar.gz from https://huggingface.co/datasets/NPULH/LLMRouterBench (SHA256 b79f8cde1a6f029c2efa663a3a3b6f7748defb22341fe59f328cebef6648c8f1).
Check out https://github.com/ynulihao/LLMRouterBench at 811df08b1b37646064eeb8cb6acfd498bf99885a.
Download https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41 with tokenizer, config and model.safetensors. Start in the unpacked package, replace paths and use a fresh work directory.

    python -m pip install -r requirements.txt
    python -I R2Router_reproduction/scripts/lrb4_prep.py /path/to/LLMRouterBench /path/to/bench-release.tar.gz work perf
    python -I R2Router_reproduction/scripts/lrb4_encode.py work/perf /path/to/all-MiniLM-L6-v2
    python -I R2Router_reproduction/scripts/lrb4_fit.py work/perf
    python -I R2Router_reproduction/scripts/lrb4_export.py work/perf rebuilt.csv
    cmp decisions.csv rebuilt.csv

CPU kernels, parallelism and math libraries may affect clustering and near ties. The CSV records the actual choices for this run. SHA256 39e9fb599b6630898364ad9d4916830710dd5d04017f70966a104a776b8503d1.
