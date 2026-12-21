# LLMRouterBench submissions

Two offline, single-model routing methods for [LLMRouterBench](https://llmrouterbench.github.io/). Each release contains the model chosen for every held-out prompt, the router and data adapter, pinned dependencies and instructions for rebuilding the decisions.

| Track | Router | Release | Decisions |
|---|---|---|---:|
| Performance–Cost | MiniLM-320NN | [cost-v1.0.0](https://github.com/sfjalk/LLMRouterBench-Submissions/releases/tag/cost-v1.0.0) | 392,490 |
| Performance | MiniLM-WeightedClusters | [performance-v1.0.0](https://github.com/sfjalk/LLMRouterBench-Submissions/releases/tag/performance-v1.0.0) | 17,247 |

## Methods

**MiniLM-320NN** estimates each model’s quality from the 320 closest training prompts. It uses the model’s mean training cost to trade quality against spending across 21 settings.

**MiniLM-WeightedClusters** fits 120 clusters on the training embeddings. It weights the eight closest clusters by query similarity and chooses the model with the highest weighted training score.

Both methods use frozen all-MiniLM-L6-v2 embeddings and five 70/30 prompt splits from the [benchmark loader](https://github.com/ynulihao/LLMRouterBench/tree/811df08b1b37646064eeb8cb6acfd498bf99885a). The benchmark was used in earlier development. See the README in each versioned archive for input truncation, coverage details and reproduction commands. The benchmark maintainers determine official scores and leaderboard inclusion.
