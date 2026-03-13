# codertest01

## Project: Command-Line Alarm Clock

This repository contains a simple command-line alarm clock application that has been refactored into a modular package structure.

### Files

- `alarm.py` - Main entry point script (refactored version)
- `simple_alarm.py` - Original single-file version (preserved for reference)
- `alarm_clock/` - Refactored package directory
  - `__init__.py` - Package initialization
  - `__main__.py` - Module entry point (allows `python -m alarm_clock`)
  - `cli.py` - Command-line interface logic
  - `time_parser.py` - Time parsing utilities
  - `sound_player.py` - Sound playback module
  - `README.md` - Package documentation

### Quick Start

```bash
# Set alarm for specific time
python alarm.py -t 08:30

# Set alarm with delay
python alarm.py -d 5m

# Run as module
python -m alarm_clock -t 14:30
```

See `alarm_clock/README.md` for detailed documentation.
