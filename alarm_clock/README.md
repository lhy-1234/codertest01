# alarm_clock

A simple command-line alarm clock package.

## Features

- Set alarms for specific times (HH:MM or HH:MM:SS format)
- Set alarms with delays (seconds, minutes, hours)
- Platform-specific sound playback (Windows, Linux, macOS)
- Fallback to visual alerts when sound is unavailable
- Clean, modular code structure

## Installation

No external dependencies required for basic functionality. Uses only Python standard library modules.

## Usage

### As a script

```bash
python alarm.py -t 08:30          # Set alarm for 8:30 AM
python alarm.py -d 5m             # Set alarm for 5 minutes from now
python alarm.py --time 23:59:59   # Set alarm for 11:59:59 PM
python alarm.py --delay 2h        # Set alarm for 2 hours from now
```

### As a module

```bash
python -m alarm_clock -t 14:30    # Run as a module
```

### Command-line options

```
-t, --time    Set alarm for a specific time (HH:MM or HH:MM:SS)
-d, --delay   Set alarm for a delay (e.g., 5m, 2h, 30s)
-h, --help    Show help message
```

## Project Structure

```
alarm_clock/
├── __init__.py         # Package initialization
├── __main__.py         # Module entry point
├── cli.py              # Command-line interface
├── time_parser.py      # Time parsing utilities
└── sound_player.py     # Sound playback module

alarm.py                # Main script (backward compatible)
simple_alarm.py         # Original version (preserved)
README.md               # This file
```

## Examples

Set an alarm for a specific time:
```bash
python alarm.py -t 09:00
```

Set an alarm for 30 minutes from now:
```bash
python alarm.py -d 30m
```

Set an alarm for 1 hour and 30 minutes from now:
```bash
python alarm.py -d 90m
```

## Stopping the Alarm

Press `Ctrl+C` to stop the alarm at any time.

## License

This project is provided as-is for educational purposes.
