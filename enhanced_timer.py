#!/usr/bin/env python3
import time
import sys
import argparse

def countdown_timer(seconds, show_steps=False):
    """A simple countdown timer"""
    if show_steps:
        print(f"Starting countdown from {seconds} seconds...")
    
    for i in range(seconds, -1, -1):
        mins, secs = divmod(i, 60)
        hours, mins = divmod(mins, 60)
        timer = '{:02d}:{:02d}:{:02d}'.format(hours, mins, secs)
        
        # Print with newline if showing steps, otherwise use carriage return
        if show_steps:
            print(f"{timer}")
        else:
            print(f"\r{timer}", end="", flush=True)
        
        if i > 0:
            time.sleep(1)
    
    print("\nTime's up! 🎉")

def main():
    parser = argparse.ArgumentParser(description="A simple countdown timer")
    parser.add_argument("seconds", type=int, help="Number of seconds to count down from")
    parser.add_argument("--show-steps", action="store_true", 
                        help="Show each step of the countdown")
    
    args = parser.parse_args()
    
    if args.seconds < 0:
        print("Please enter a positive number of seconds")
        sys.exit(1)
    
    try:
        countdown_timer(args.seconds, args.show_steps)
    except KeyboardInterrupt:
        print("\nTimer interrupted!")
        sys.exit(0)

if __name__ == "__main__":
    main()