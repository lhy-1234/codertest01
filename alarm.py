#!/usr/bin/env python3
"""Command-line alarm clock - refactored version.

This module provides a simple command-line alarm clock with support for:
- Setting alarms for specific times (HH:MM or HH:MM:SS)
- Setting alarms with delays (e.g., 5m, 2h, 30s)
- Platform-specific sound playback with fallbacks

Usage:
    python alarm.py -t 08:30        Set alarm for 8:30 AM
    python alarm.py -d 5m           Set alarm for 5 minutes from now
    python alarm.py --time 23:59    Set alarm for 11:59 PM
    python alarm.py --delay 2h      Set alarm for 2 hours from now
"""

import sys
from alarm_clock.cli import main

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nAlarm cancelled.")
        sys.exit(0)
