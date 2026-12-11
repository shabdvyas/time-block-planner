# Time Block Planner

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Divide the day into focused time blocks and see exactly where your free time is.

## Features

- Add named blocks with start/end times and a category (focus, study, break, health…)
- Overlap detection — clashing blocks are refused
- Total planned time in hours and minutes
- Free-time finder for the 06:00–22:00 day
- Blocks saved to `blocks.json`

## How to Run

```bash
python3 time_block_planner.py --demo
python3 time_block_planner.py add "Deep work" 09:00 11:00 focus
python3 time_block_planner.py blocks
python3 time_block_planner.py free
python3 time_block_planner.py
```

## Example output

```
Your Time Blocks
--------------------------------------------------
07:00-09:00  (120 min)  Morning study  [study]
09:30-11:30  (120 min)  Deep work - coding  [focus]
13:00-14:00  (60 min)  Lunch + walk  [break]
17:00-18:00  (60 min)  Gym  [health]
--------------------------------------------------
Planned time: 360 min (6h 0m)
Free time between 06:00 and 22:00:
  06:00-07:00  (60 min free)
  09:00-09:30  (30 min free)
```

## Author

Author: Shabd Vyas
