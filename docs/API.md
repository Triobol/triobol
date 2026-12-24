# Opportunity API · Local preview

This example shows how an API builder could inspect a product idea and a hypothetical break-even point. It uses a single [fictional response](../examples/sample.json). It does not run a recommendation model or contact a provider.

## Start the preview

Use Python 3.10 or later. No packages, credentials, or paid accounts are required.

```sh
git clone https://github.com/Triobol/triobol.git
cd triobol
python3 examples/preview.py
```

Leave that terminal open. The preview listens only on your computer. In a second terminal, run the following command.

```sh
curl -fsS 'http://127.0.0.1:8787/api/v1/opportunities?category=search-web'
```

The demo accepts only this GET request. A missing or different query returns HTTP 400. An unknown path returns HTTP 404. Stop the preview with Ctrl+C.

## Read the response in Python

From the repository root in your second terminal, run the [sample client](../examples/client.py).

```sh
python3 examples/client.py
```

Expected output

```text
Source freshness check
Check ten fictional results against a known set of timestamps.
Break-even calls per month: 10000
```

## Interpret the numbers

| Field | Meaning in this example |
| --- | --- |
| `results[0].test` | A small experiment to run before investing in the idea. |
| `results[0].matching_providers` | A fictional count illustrating the response format. |
| `economics.contribution_per_call_usd` | A $0.010 sale price minus $0.004 variable cost per call. |
| `economics.break_even_calls_per_month` | $60 in monthly fixed costs divided by $0.006 per call. |
| `charged_usd` and `payment_authorized` | Zero and false. Nothing is purchased. |

The 10,000 calls are a break-even assumption, not a demand forecast. The preview always returns the same example. The hosted service does not accept public requests.

[Triobol](../README.md) · [Free beta for agent developers](../BETA.md)
