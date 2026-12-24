# Triobol

**Every token counts.** Triobol helps developers choose APIs for AI agents by comparing what it takes to finish a task correctly.

[Free beta](BETA.md) · [Run the API example](docs/API.md) · [Get study updates](https://github.com/Triobol/triobol/discussions/1)

## What does a successful answer cost?

Imagine your agent needs a source published in the last 24 hours. A cheap search returns an older source twice before finding a usable result. A more expensive search finds it on the first try.

| Fictional search | Price per call | Calls | Cost for one valid answer |
| --- | ---: | ---: | ---: |
| Provider A | $0.003 | 3 | $0.009 |
| Provider B | $0.006 | 1 | $0.006 |

The cheaper call cost more to finish the task. This illustration holds all other costs equal. In the beta, we also account for model usage, integration costs, elapsed time, and failures. A result that misses a required source does not count as a success.

## Try Triobol

- **Building a search or extraction agent?** [Read the four-task beta plan](BETA.md). We’re looking for three developers or teams to compare their own provider choices with guided choices.
- **Exploring the API?** [Run a local example](docs/API.md) with Python or curl. It shows a separate use case for API builders, exploring a product idea and its break-even point.

The examples use fictional data. The hosted API is not open to the public. This repository contains documentation and sample clients. The recommendation engine and operational datasets remain private.
