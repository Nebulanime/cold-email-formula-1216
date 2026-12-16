# Cold Email Formula Any Sales Team Can Send

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![Current rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/Nebulanime/cold-email-formula-1216/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![Reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/Nebulanime/cold-email-formula-1216/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

A reusable cold email formula that fits any product or market: three distinct subject-line variants, an easy-to-fill opener, one low-friction call to action, and a copy-paste follow-up. The full entry stays under 1,000 characters.

```text
SUBJECTS: [Company] + [trigger in 3 words] | [Pain point] at [Company]? | How [peer company] cut [metric] [X]%

Hi [First name],
Saw [specific trigger: hiring/launch/post] at [Company] — teams at that stage usually hit [pain point] next.
We help [role] teams [outcome] without [usual cost/hassle]; [peer company] cut [metric] by [X]% in [timeframe].
Worth a look? Reply 'send' and I'll share the 2-minute breakdown — no call needed.

[Your name]

FOLLOW-UP (3 days later):
Hi [First name], floating this up — want the [peer company] breakdown, or should I close the loop?
```

Usage:

```bash
python3 main.py
```

This standard-library-only script validates that the entry is non-empty and at most 1,000 characters, creates `/output` if needed, and writes the exact text to `/output/entry.txt` without a trailing newline.
