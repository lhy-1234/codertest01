#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple Alarm Clock
"""

import time
import sys

def set_alarm(seconds):
    """Sets an alarm for the specified number of seconds from now."""
    print(f"Alarm set for {seconds} seconds from now.")
    time.sleep(seconds)
    print("\n*** ALARM! ***")
    # In a real application, you might want to play a sound here.
    # For simplicity, we'll just print a message.

def main():
    """Main function to get user input and start the alarm."""
    if len(sys.argv) > 1:
        try:
            seconds = int(sys.argv[1])
        except ValueError:
            print("Invalid input. Please provide the number of seconds.")
            sys.exit(1)
    else:
        try:
            seconds = int(input("Enter the number of seconds for the alarm: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            sys.exit(1)

    set_alarm(seconds)

if __name__ == "__main__":
    main()