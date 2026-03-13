"""CLI interface for the alarm clock."""

import argparse
import sys
from datetime import datetime

from .time_parser import parse_time, parse_delay, calculate_alarm_time
from .sound_player import play_alarm_sound


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser.
    
    Returns:
        Configured ArgumentParser instance.
    """
    parser = argparse.ArgumentParser(
        description="A simple command-line alarm clock.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s -t 08:30          Set alarm for 8:30 AM
  %(prog)s -t 23:59:59       Set alarm for 11:59:59 PM
  %(prog)s -d 5m             Set alarm for 5 minutes from now
  %(prog)s -d 2h             Set alarm for 2 hours from now
  %(prog)s -d 30s            Set alarm for 30 seconds from now
        """
    )
    parser.add_argument(
        '-t', '--time',
        type=parse_time,
        help='Set alarm for a specific time (HH:MM or HH:MM:SS).'
    )
    parser.add_argument(
        '-d', '--delay',
        type=parse_delay,
        help="Set alarm for a delay (e.g., 5m, 2h, 30s)."
    )
    return parser


def format_alarm_time(alarm_time: datetime, delay_seconds: int = None) -> str:
    """Format the alarm time for display.
    
    Args:
        alarm_time: The datetime when alarm will trigger.
        delay_seconds: Optional delay in seconds.
        
    Returns:
        Formatted string representation of the alarm time.
    """
    base_msg = f"Alarm set for {alarm_time.strftime('%Y-%m-%d %H:%M:%S')}"
    if delay_seconds is not None:
        base_msg += f" ({delay_seconds} seconds from now)"
    return base_msg


def run_alarm(target_time=None, delay_seconds=None):
    """Run the alarm clock with specified parameters.
    
    Args:
        target_time: Specific time to set alarm for.
        delay_seconds: Delay in seconds from now.
    """
    try:
        alarm_time = calculate_alarm_time(target_time, delay_seconds)
        
        # Display alarm information
        print(format_alarm_time(alarm_time, delay_seconds))
        
        # Main loop - wait until alarm time
        while True:
            now = datetime.now()
            if now >= alarm_time:
                play_alarm_sound()
                break
            # Use shorter sleep interval for more responsive cancellation
            time.sleep(0.5)
            
    except KeyboardInterrupt:
        print("\nAlarm cancelled.")
        sys.exit(0)


def main():
    """Main entry point for the alarm clock CLI."""
    parser = create_parser()
    args = parser.parse_args()

    # Validate that at least one option is provided
    if not args.time and not args.delay:
        parser.print_help()
        sys.exit(1)

    # Run the alarm with parsed arguments
    run_alarm(
        target_time=args.time,
        delay_seconds=args.delay if args.delay else None
    )


if __name__ == "__main__":
    main()
