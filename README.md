# Agent Budget Lab

A deterministic Python sandbox for experimenting with cost and step limits on tool-using agent workflows. It can reject over-budget operations before executing a callback and stop a failed or completed workflow. No external API or model is required.

## Run
Python 3.10+.

```sh
python agent_budget.py
python -m unittest discover -s tests -v
```

The demo compares a three-step workflow across credit budgets of 2, 4 and 10 and prints JSON reports. Credits are abstract integer units, not actual tokens, money, or provider usage.

## Design
- Limits are validated nonnegative integers.
- Step costs are checked before callback execution.
- A completion flag terminates the workflow; tool errors halt and count the attempted work.
- The simulator does not measure elapsed time, interrupt hanging callbacks, enforce process/network restrictions, or estimate LLM provider charges. Production use requires an independent execution sandbox, trusted cost estimates and timeouts.

## Contributing
Add reproducible traces, tests of edge cases, or integration adapters with mock tools. Do not include secrets or real billing data.
