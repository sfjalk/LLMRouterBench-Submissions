# RillRouter

RillRouter uses past model scores on similar queries to choose one model for a new query. **RillRouter-C** retrieves individual examples and accounts for inference cost. **RillRouter-P** looks up groups of similar examples and optimizes for answer quality.

Both variants encode the query with a frozen [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) encoder. We truncate inputs to 256 tokens, average the token embeddings over non-padding positions and normalize the resulting 384-dimensional vector. At routing time, the only inputs are the query and the list of available models.

## RillRouter-C · Cost-aware nearest neighbors

For each query, RillRouter-C retrieves the 320 training prompts with the highest cosine similarity. Each candidate model gets a quality estimate equal to its average score on those prompts. Missing scores are skipped. If a model has no scores in the neighborhood, its average across the training split serves as the fallback.

The router chooses the available model with the highest value of

```text
estimated quality on similar prompts − λ × mean cost per call
```

Quality varies with the query. Cost is a per-model average in dollars over the training split. At λ = 0, only quality matters. As λ increases, a more expensive model needs a larger predicted quality advantage to justify its cost.

## RillRouter-P · Similarity-weighted clusters

RillRouter-P fits 120 K-means clusters to the training embeddings. Each cluster stores a table of average scores, one per model.

For a new query, the router finds the eight closest cluster centers by cosine similarity. It converts their similarities into weights with a softmax temperature of 0.05 and uses the same weights to combine the eight score tables. The available model with the highest weighted score wins.

This lets a query near a cluster boundary draw on examples from several groups. At inference time, the router needs only the cluster centers and score tables alongside the encoder.

## Reproduction

| Variant | Model pool | Configurations | Versioned package |
|---|---:|---:|---|
| RillRouter-C | 13 | 21 cost settings | [Performance–Cost](https://github.com/sfjalk/LLMRouterBench-Submissions/releases/tag/rillrouter-c-v1.0.0) |
| RillRouter-P | 20 | 1 quality setting | [Performance](https://github.com/sfjalk/LLMRouterBench-Submissions/releases/tag/rillrouter-p-v1.0.0) |

Each package includes the routing code, per-query model choices and reproduction commands. We fit each variant separately on the training portion of five [LLMRouterBench prompt splits](https://github.com/ynulihao/LLMRouterBench/tree/811df08b1b37646064eeb8cb6acfd498bf99885a). We used the benchmark during development.
