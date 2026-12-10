# Garland Defence Logistics AI Starter — US$99

A simple, **non-weapon, non-combat** administrative support tool for
defence logistics and training planning. Demo / educational only.

## What it does

- Loads training, equipment and supply data from a JSON file
- Lists training sessions, sorted by date and time
- Flags **scheduling conflicts** — same time and same location
- Tracks equipment maintenance dates and flags **overdue** and **due-soon** items
- Lists planned supply deliveries by date
- Runs offline, standard-library Python only, no network access

## What it does NOT do

- **No weapons, no targeting, no surveillance, no intelligence, no combat operations.**
- No autonomous decisions — **human-in-the-loop only**. A person must review
  every plan before acting.
- No classified data, no real defence systems, no real people or units.
  All included data is made-up sample data.
- Not for operational military use. Any real defence work needs proper
  authorisation, clearance and professional review.
- No guarantee of accuracy or suitability. See SAFETY.md.

## Setup — 5 steps

1. Make sure Python 3 is installed: `python3 --version`
2. Download / unzip this kit
3. Open a terminal in the kit folder
4. Run the demo: `python3 logistics.py --demo`
5. To use your own data, copy `sample_data.json`, edit it in the same
   format, and run: `python3 logistics.py your-data.json`

## Files

| File | What it is |
|---|---|
| `logistics.py` | The tool — Python, standard library only |
| `sample_data.json` | 5 sample training sessions, 3 equipment items, 2 supply deliveries — all made up |
| `README.md` | This file |
| `SAFETY.md` | Safety and scope statement — read it first |
| `config.example.json` | Example settings, no real keys |

## Price

**US$99 one-off** — by Joel Garland / Garland AI.

## Limits

Demo / educational only. Do not enter real, sensitive or classified data.
Do not use it to make operational decisions without human review and
proper authorisation.
