# RillRouter

RillRouter selects one language model for each query. We evaluated two variants on [LLMRouterBench](https://llmrouterbench.github.io/).

| Variant | Track | Objective |
|---|---|---|
| RillRouter-C | Performance–Cost | Balance predicted response quality and inference cost. |
| RillRouter-P | Performance | Maximize predicted response quality. |

Both variants use only the query and eligible model list at inference time. We used the benchmark during development. These runs have not been verified by the leaderboard maintainers.
