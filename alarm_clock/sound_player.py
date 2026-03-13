"""Sound player module for the alarm clock."""

import sys
import time
import os


def play_alarm_sound():
    """Plays an alarm sound with platform-specific fallbacks.
    
    This function attempts to play a system sound based on the platform.
    If sound playback fails, it falls back to printing alarm messages.
    The function runs indefinitely until interrupted by the user.
    """
    try:
        print("\nALARM! ALARM! ALARM!")
        print("Press Ctrl+C to stop.")
        
        _play_platform_sound()
        
        # Keep the program alive until the user interrupts
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nAlarm stopped.")
        sys.exit(0)
    except Exception as e:
        print(f"An error occurred while trying to play sound: {e}")
        _fallback_alarm_loop()


def _play_platform_sound():
    """Play sound based on the current platform."""
    if sys.platform == "win32":
        _play_windows_sound()
    elif sys.platform.startswith("linux"):
        _play_linux_sound()
    elif sys.platform == "darwin":  # macOS
        _play_macos_sound()


def _play_windows_sound():
    """Play beep sound on Windows."""
    import winsound
    # Play Windows beep sound multiple times
    for _ in range(5):
        winsound.Beep(1000, 500)  # frequency, duration_ms
        time.sleep(0.5)


def _play_linux_sound():
    """Try to play system sound on Linux."""
    # Try common sound players and files
    commands = [
        'paplay /usr/share/sounds/freedesktop/stereo/bell.oga 2>/dev/null',
        'aplay /usr/share/sounds/alsa/Front_Center.wav 2>/dev/null',
        'echo -e "\\a"'  # Terminal bell as last resort
    ]
    for cmd in commands:
        result = os.system(f'{cmd} &')
        if result == 0:
            break


def _play_macos_sound():
    """Play system sound on macOS."""
    os.system('afplay /System/Library/Sounds/Ping.aiff &')


def _fallback_alarm_loop():
    """Fallback alarm loop when sound is unavailable."""
    try:
        while True:
            print("ALARM! ALARM! ALARM! (Sound unavailable)")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nAlarm stopped.")
        sys.exit(0)
