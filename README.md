# practice-date-names

**This is a practice project of [GitRanks](https://gitranks.com). It is used to try GitRanks Contribute, and its
issues are real but small** (one asks for more than this project's own limit takes). Most pull requests are closed
after two days so that the next person can work on the same issue.

Month and weekday names in several languages, and dates written out as people say them.

```
$ python3 -m date_names 2026-05-01
Friday, May 1st, 2026
2026-W18, from Monday, April 27th, 2026
$ python3 -m date_names 2026-05-01 --language de
Freitag, 1. Mai 2026
2026-W18, from Montag, 27. April 2026
```

## Use

It needs Python 3.9 or newer and nothing else. It is not on PyPI: clone it, and run it as above or install it with
`python3 -m pip install .`, which adds the command `date-names`.

| Function | What it answers |
| --- | --- |
| `month_name(5, "de")` | `Mai` |
| `weekday_name(7)` | `Sunday`; 1 is Monday, as ISO 8601 counts |
| `parse_month("Sep")` | `9`, from a whole name or its first letters, three at least |
| `long_date(day, "de")` | The date written out |
| `week_start(day, "sunday")` | The first day of the week that the day is in; weeks start on `monday` when nothing is said |
| `week_number(day)` | The week as ISO 8601 writes it, such as `2026-W05` |
| `days_between(start, end)` | How many days from one date to the other |
| `languages()` | The languages there are names in |

The names are in `date_names/names.json`, one name a line.

## Work on it

`python3 -m unittest discover -s tests` runs the tests. See [CONTRIBUTING.md](CONTRIBUTING.md) before you open a pull
request: this project has a limit on how large one can be.

## License

MIT
