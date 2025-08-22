#!/usr/bin/env python3
import time
import sys

def countdown_timer(seconds):
    """A simple countdown timer"""
    for i in range(seconds, -1, -1):
        mins, secs = divmod(i, 60)
        hours, mins = divmod(mins, 60)
        timer = '{:02d}:{:02d}:{:02d}'.format(hours, mins, secs)
        print(f"\r{timer}", end="", flush=True)
        if i > 0:
            time.sleep(1)
    
    print("\nTime's up!")

def main():
    if len(sys.argv) != 2:
        print("Usage: python timer.py <seconds>")
        print("Example: python timer.py 60")
        sys.exit(1)
    
    try:
        seconds = int(sys.argv[1])
        if seconds < 0:
            print("Please enter a positive number of seconds")
            sys.exit(1)
        countdown_timer(seconds)
    except ValueError:
        print("Please enter a valid integer for seconds")
        sys.exit(1)

if __name__ == "__main__":
    main()