"""Time parsing utilities for the alarm clock."""

from datetime import datetime, timedelta
import argparse


def parse_time(time_str: str) -> datetime.time:
    """Parses a time string like '10:30' or '23:59:59'.
    
    Args:
        time_str: Time string in HH:MM or HH:MM:SS format.
        
    Returns:
        datetime.time object.
        
    Raises:
        argparse.ArgumentTypeError: If the time format is invalid.
    """
    try:
        if len(time_str.split(':')) == 2:
            return datetime.strptime(time_str, '%H:%M').time()
        else:
            return datetime.strptime(time_str, '%H:%M:%S').time()
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"Invalid time format: {time_str}. Expected HH:MM or HH:MM:SS"
        )


def parse_delay(delay_str: str) -> int:
    """Parses a delay string like '5m', '2h', '30s'.
    
    Args:
        delay_str: Delay string with number and unit (s, m, h).
        
    Returns:
        Delay in seconds.
        
    Raises:
        argparse.ArgumentTypeError: If the delay format is invalid.
    """
    if not delay_str:
        return 0
    
    unit = delay_str[-1].lower()
    try:
        value = int(delay_str[:-1])
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"Invalid delay format: {delay_str}. Expected a number followed by 's', 'm', or 'h'."
        )
    
    if unit == 's':
        return value
    elif unit == 'm':
        return value * 60
    elif unit == 'h':
        return value * 3600
    else:
        raise argparse.ArgumentTypeError(
            f"Invalid delay unit: {unit}. Expected 's', 'm', or 'h'."
        )


def calculate_alarm_time(
    target_time: datetime.time = None,
    delay_seconds: int = None
) -> datetime:
    """Calculate the absolute alarm time.
    
    Args:
        target_time: Specific time to set alarm for.
        delay_seconds: Delay in seconds from now.
        
    Returns:
        datetime object representing when the alarm should trigger.
    """
    now = datetime.now()
    
    if target_time is not None:
        alarm_time = datetime.combine(now.date(), target_time)
        # If the alarm time is earlier than now, set it for tomorrow
        if alarm_time <= now:
            alarm_time += timedelta(days=1)
        return alarm_time
    elif delay_seconds is not None:
        return now + timedelta(seconds=delay_seconds)
    else:
        raise ValueError("Either target_time or delay_seconds must be provided")
