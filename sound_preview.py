import winsound
import time

def clock_tick_sound(frequency=1000, duration=50):
    """
    Generates a clock tick sound using the winsound module.

    Args:
        frequency (int): The frequency of the beep in Hz (range 37-32767).
        duration (int): The duration of the beep in milliseconds.
    """
    try:
        winsound.Beep(frequency, duration)
    except RuntimeError as e:
        print(f"Could not play sound: {e}")

if __name__ == "__main__":
    print("Clock ticking simulation started. Press Ctrl+C to stop.")
    try:
        while True:
            # Play the "tick" (a short, high-pitched beep)
            clock_tick_sound(frequency=1500, duration=50)
            time.sleep(0.5) # Half-second pause
            
            # Play the "tock" (a slightly lower-pitched beep)
            clock_tick_sound(frequency=1000, duration=50)
            time.sleep(0.5) # Half-second pause

    except KeyboardInterrupt:
        print("\nClock ticking stopped.")
