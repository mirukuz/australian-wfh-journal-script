# WFH Diary CSV Generator

Generate a Work-From-Home diary CSV for weekdays (Mon–Fri) within a date range, excluding Australian public holidays for a selected state or territory.

This repository documents the usage of `wfh.py`, located at:

- `/Users/mollyzhou/Documents/wfh.py`

You can run it from anywhere; examples below assume macOS.

---

## Features

- **Weekdays only**: Monday to Friday.
- **Excludes AU public holidays**: Uses the `holidays` Python package per state/territory.
- **Fixed columns per row**:
  - Date (YYYY-MM-DD)
  - Start Time (default: 8:30 AM)
  - End Time (default: 5:00 PM)
  - Personal Time (default: 1)
  - Total Hours (default: 7.5)
  - Description (default: `coding and development, meeting`)
- **Configurable** via command-line flags.

---

## Requirements

- Python 3.8+
- `holidays` package

Install the dependency (once):

```bash
pip3 install holidays
```

---

## Usage

Basic usage (defaults to July 2025 in NSW):

```bash
python3 ~/Documents/wfh.py
```

Custom date range and state:

```bash
python3 ~/Documents/wfh.py \
  --start 2024-07-01 \
  --end 2025-06-30 \
  --state VIC \
  --out ~/Documents/wfh_diary.csv
```

### CLI Options

- `--start YYYY-MM-DD`  Start date inclusive. Default: `2025-07-01`
- `--end YYYY-MM-DD`    End date inclusive. Default: `2025-07-31`
- `--state CODE`        AU state/territory: `ACT, NSW, NT, QLD, SA, TAS, VIC, WA`. Default: `NSW`
- `--out PATH`          Output CSV path. Default: `./wfh_<YYYY-MM>.csv`
- `--desc TEXT`         Description text. Default: `coding and development, meeting`
- `--start-time TEXT`   Start time text. Default: `8:30 AM`
- `--end-time TEXT`     End time text. Default: `5:00 PM`
- `--personal-time N`   Personal time (hours). Default: `1`
- `--total-hours N`     Total hours. Default: `7.5`

### State/Territory Codes

- ACT, NSW, NT, QLD, SA, TAS, VIC, WA

These codes map to public holiday sets from the `holidays` package for Australia.

---

## Output

The CSV will contain rows for each weekday in the specified range, excluding public holidays for the chosen state. Example columns:

```
Date,Start Time,End Time,Personal Time,Total Hours,Description
2024-07-01,8:30 AM,5:00 PM,1,7.5,coding and development, meeting
...
```

---

## Make the script executable (optional)

```bash
chmod +x ~/Documents/wfh.py
# Now you can run it directly
~/Documents/wfh.py --start 2024-07-01 --end 2025-06-30 --state VIC --out ~/Documents/wfh_diary.csv
```

---

## Troubleshooting

- **Command not found / exit code 127**: Use `python3` instead of `python` on macOS.
- **Missing dependency**: Install `holidays` with `pip3 install holidays`.
- **Invalid date format**: Use `YYYY-MM-DD`.
- **Unsupported state**: Use one of `ACT, NSW, NT, QLD, SA, TAS, VIC, WA`.

---

## License

Private/internal use. Adjust as needed.
