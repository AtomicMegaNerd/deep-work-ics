# Deep Work ICS LLM Instructions

Follow the instructions in this document meticulously. No exceptions.

This is a basic Python app that reads a calendar at a given published URL and then it creates
deep work blocks in an ICS file, avoiding conflicts with existing meetings. It tries to maximize
the number of deep work blocks while meeting the cosntraints.

## Workflow

- Read published calendar ICS from url and parse it into Appointment objects.
- Create a list of Appointment objects that are our deep work blocks. They follow these rules:
  - Must start after `work_start`.
  - Must conclude before `work_end`.
  - Cannot conflict with any appointments from `input_calendar_url`
  - Must be `block_len` minutes long.
  - Must have at least `block_gap` minutes gap after each deep work block
  - Just assign blocks around conflicts. Do not double book.
  - Try to assign as many deep work blocks as possible up to `max_blocks`. However less blocks are
    acceptable when there are conflicts.
  - We don't care about morning vs. afternoon. Just fill any blocks that we can in harmony with
    these rules.
- Run the validator to ensure our blocks meet the requirements. All validators must pass
  before the ICS can be written.
- We can explore different algorithms for iterating on sets of work blocks that fail validation.
- Write out an ICS file to the specified output folder trhat contains our deep work blocks.

### Preferred Times

If there are no conflicts at all these are the default block times that I would like to use:

#### Morning

- 09:30 - 10:00
- 10:10 - 10:40
- 10:50 - 11:20
- 11:30 - 12:00

#### Afternoon

- 13:15 - 13:45
- 13:55 - 14:25
- 14:45 - 15:15
- 15:25 - 15:55

However, we want to be dynamic when there are conflicts and try to optimize.

## Configuration

### Command line flags

### Config file

We use a `conf/config.toml` file with the following layout:

```toml
work_start = "08:00"
work_end = "16:30"
block_len = 30
block_gap = 10
max_blocks = 8
tz = "America/Edmonton"
name = "Deep Work"
input_ics_url = "*****"
```

### Options

- work_start - No blocks can start before this time.
- work_end - No blocks can end after this time.
- block_len - The length of each block in minutes.
- block_gap - How many minutes must be added as a gap after each block.
- max_blocks - The max number of blocks we can add to the day.
- tz - The time zone
- name - This is the name of each event. Also we set categories to this same value.
- input_ics_url - The ICS string for the input calendar we use to get the existing events.

## Project Structure

```
.
├── AGENTS.md # This file
├── CHANGELOG.md # Keep a Changelog format
├── conf
│   └── config.toml # The configuration file
├── example
│   └── deep-work-20260305.ics # Example of valid ICS we can use for tests
├── out
│   ├── deep-work-blocks-20260305.ics # Output file
├── pyproject.toml # Project configuration, we use uv
├── README.md # Instructions for the humans
├── src
│   └── deep_work_ics # base app package
│       ├── __init__.py # main() lives here
│       ├── ics.py # handles writing to ics
│       ├── input_cal.py # Reading the input cal
│       ├── models.py # models
│       ├── workflow.py # orchestrator that builds and runs the workflow
├── test # Unit tests
└── uv.lock
```

## Tooling

To run the tests:

```bash
uv run pytest test
```

To run the linter:

```bash
uv tool run ruff check --fix .
```

```bash
uv tool run ruff format .
```

To run the app:

```bash
uv run deep-work-ics
```

## Coding Rules

- Python 3.14 must be used.
- Always run pytest, ruff linter, and ruff formatter to verify changes.
- We use `uv` for everything (building, dependencies, running python tools, etc).
- We are using the following libraries:
  - **icalendar** - Reading and writing ICS
  - **icalevents** - Make extracting events on the day easier.
  - **pydantic** - All of our data types must be Pydantic v2 models
  - **requests** - For querying our calendar
  - **python_dateutil** - Convenience functions for making time calculations easier
- Use tommlib for loading the config toml.
- All imports must be on top of the file.
- All validation must be doing using pydantic; custom validators are fine.
- Model classes can only use the following types from the standard library for time:
  - date
  - datetime
  - timedelta
  - time
- No nested loops.
- No nested functions.
- Keep each function small.
- The code needs to be as simple as possible.
- Use a well supported library instead of writing it ourselves.
- Every function needs to be testable with mocks.
- All tests in pytest should use parameterized table tests using `@pytest.mark.parametrize`.

## Library Documentation

[icalevents docs](https://icalevents.readthedocs.io/en/latest/)
[pydantic docs](https://docs.pydantic.dev/latest/)
[icalendar docs](https://icalendar.readthedocs.io/en/stable/index.html)
[requests docs](https://requests.readthedocs.io/en/latest/)
[pytests docs](https://docs.pytest.org/en/stable/contents.html)
