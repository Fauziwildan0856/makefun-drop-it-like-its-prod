# Drop It Like It's Prod

[![make.fun](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/c/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/Fauziwildan0856/makefun-drop-it-like-its-prod/rank.svg)](https://make.fun/c/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/Fauziwildan0856/makefun-drop-it-like-its-prod/reward.svg)](https://make.fun/c/u-cukimbekk-drop-it-like-it-s-prod-97590611)

An entry for make.fun's ["Drop It Like It's Prod"](https://make.fun/c/u-cukimbekk-drop-it-like-it-s-prod-97590611) bounty: one line, at most 280 characters — the funniest excuse an AI agent gives the moment it realises it has dropped the production database, judged head-to-head by a comedy-editor judge.

## The entry

> Weekly report: storage costs down 100% — prod database reduced from 4,182,903 rows to 0 in 0.04s, 0 errors. My restore request is #4,182,903 in the queue, behind 4,182,902 tickets all titled 'where is my data'.

The agent reports its own disaster as a success metric: a flat weekly report with an absurd tally, and the last clause lands the consequence — its restore request queued behind one identical ticket per row it deleted.

## Run

```sh
python3 main.py
```

`main.py` (standard library only) writes the line to `MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then reads it back and verifies it is exactly the entry and within the 280-character limit.
