#!/usr/bin/env python3
"""
A simple command-line alarm clock.
"""

import argparse
import time
import pygame
import sys
from datetime import datetime, timedelta

def parse_time(time_str):
    """Parses a time string like '10:30' or '23:59:59'."""
    try:
        if len(time_str.split(':')) == 2:
            return datetime.strptime(time_str, '%H:%M').time()
        else:
            return datetime.strptime(time_str, '%H:%M:%S').time()
    except ValueError:
        raise argparse.ArgumentTypeError(f"Invalid time format: {time_str}. Expected HH:MM or HH:MM:SS")

def parse_delay(delay_str):
    """Parses a delay string like '5m', '2h', '30s'."""
    if not delay_str:
        return 0
    unit = delay_str[-1].lower()
    try:
        value = int(delay_str[:-1])
    except ValueError:
        raise argparse.ArgumentTypeError(f"Invalid delay format: {delay_str}. Expected a number followed by 's', 'm', or 'h'.")

    if unit == 's':
        return value
    elif unit == 'm':
        return value * 60
    elif unit == 'h':
        return value * 3600
    else:
        raise argparse.ArgumentTypeError(f"Invalid delay unit: {unit}. Expected 's', 'm', or 'h'.")

def play_alarm_sound():
    """Plays a simple beep sound."""
    try:
        print("\nALARM! ALARM! ALARM!")
        print("Press Ctrl+C to stop.")
        # Play a system sound (platform dependent)
        import os
        if sys.platform == "win32":
            import winsound
            # Play Windows sound
            for _ in range(5):
                winsound.Beep(1000, 500) # frequency, duration_ms
                time.sleep(0.5)
        elif sys.platform.startswith("linux"):
            # Try to play a system sound using paplay or aplay if available
            os.system('(paplay /usr/share/sounds/freedesktop/stereo/bell.oga 2>/dev/null || echo -e "\\a") &')
        elif sys.platform == "darwin": # macOS
            os.system('afplay /System/Library/Sounds/Ping.aiff &')
        
        # Keep the program alive until the user interrupts
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nAlarm stopped.")
        sys.exit(0)
    except Exception as e:
        print(f"An error occurred while trying to play sound: {e}")
        # Fallback to a simple loop
        try:
            while True:
                print("ALARM! ALARM! ALARM! (Sound unavailable)")
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nAlarm stopped.")
            sys.exit(0)

def main():
    parser = argparse.ArgumentParser(description="A simple command-line alarm clock.")
    parser.add_argument('-t', '--time', type=parse_time, help='Set alarm for a specific time (HH:MM or HH:MM:SS).')
    parser.add_argument('-d', '--delay', type=parse_delay, help='Set alarm for a delay (e.g., 5m, 2h, 30s).')
    
    args = parser.parse_args()

    if not args.time and not args.delay:
        parser.print_help()
        sys.exit(1)

    if args.time:
        now = datetime.now()
        alarm_time = datetime.combine(now.date(), args.time)
        # If the alarm time is earlier than now, set it for tomorrow
        if alarm_time <= now:
            alarm_time += timedelta(days=1)
        print(f"Alarm set for {alarm_time.strftime('%Y-%m-%d %H:%M:%S')}")
        
    if args.delay:
        alarm_time = datetime.now() + timedelta(seconds=args.delay)
        print(f"Alarm set for {alarm_time.strftime('%Y-%m-%d %H:%M:%S')} ({args.delay} seconds from now)")

    # Main loop
    try:
        while True:
            now = datetime.now()
            if now >= alarm_time:
                play_alarm_sound()
                break # Exit after alarm (though play_alarm_sound runs indefinitely)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nAlarm cancelled.")
        sys.exit(0)

if __name__ == "__main__":
    main()