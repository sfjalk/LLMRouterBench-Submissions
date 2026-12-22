# RillRouter-C

LLMRouterBench Performance–Cost track. Single-choice routing with the complete official pool of 13 models.

Models: claude-sonnet-4, deepseek-v3-0324, deepseek-v3.1-terminus, deepseek-r1-0528, gemini-2.5-flash, gemini-2.5-pro, gpt-5-chat, gpt-5, qwen3-235b-a22b-2507, qwen3-235b-a22b-thinking-2507, glm-4.6, kimi-k2-0905, intern-s1

Datasets: aime, livemathbench, gpqa, hle, livecodebench, mmlupro, swe-bench, simpleqa, tau2, arenahard

## Run details

We used frozen sentence-transformers/all-MiniLM-L6-v2 embeddings (256 tokens) and the official 70/30 within-dataset prompt splits for seeds 42, 999, 2024, 2025 and 3407. Each seed uses only its training outcomes for fitting. Query text and candidate availability are the only test-time inputs. We used this benchmark during development. Different prompts can share truncated input tokens.

Each of the 21 settings selects the available model with the largest predicted quality minus a penalty for estimated cost. The quality setting has zero penalty. The other IDs use lambda- followed by the coefficient. Coefficients in order: [0, 0.1, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4, 8, 16, 32, 64, 128, 256, 512, 1024]. The package contains 392,490 choices, with 3,738 per setting and seed.

ArenaHard test 103 and HLE test 1494 have prompt variants. We preserve the original test prompts and eligible models, removing any training variants with the same dataset, split and index as a test item. Removed training counts by seed are 2, 0, 1, 2, 0. There are 3738 test prompt decisions per seed and setting. In seed 999, ArenaHard 103 appears twice with disjoint model sets. Use the selected model as well as dataset, split and index to match those records. We request confirmation of this treatment. The main run retains naturally occurring truncation collisions. A separate sensitivity check excluded matching training token sequences and is not part of this package.

## Rebuild

Use Python 3.12.6 on CPU with Git. Install requirements.txt in a fresh environment. Obtain the official bench-release.tar.gz from the LLMRouterBench repository (SHA256 b79f8cde1a6f029c2efa663a3a3b6f7748defb22341fe59f328cebef6648c8f1). Check out https://github.com/ynulihao/LLMRouterBench at 811df08b1b37646064eeb8cb6acfd498bf99885a. Download https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41 with tokenizer, config and model.safetensors. The encoder file hash is checked by the script. Start in the unpacked package, replace paths below, and use an empty work directory. The exporter loads only held-out row IDs after predictions are frozen.

    python -m pip install -r requirements.txt
    python -I R2Router_reproduction/scripts/lrb4_prep.py /path/to/LLMRouterBench /path/to/bench-release.tar.gz work cost
    python -I R2Router_reproduction/scripts/lrb4_encode.py work/cost /path/to/all-MiniLM-L6-v2
    python -I R2Router_reproduction/scripts/lrb4_fit.py work/cost
    python -I R2Router_reproduction/scripts/lrb4_export.py work/cost rebuilt.csv
    cmp decisions.csv rebuilt.csv

CPU and math-library differences can change near ties. Reference decisions SHA256 bc1fd8733eef3c939995f124c9243fa118248904dc91447a5d2554580295d3d6.
