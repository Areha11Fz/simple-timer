import winsound
import time

def play_sequence(frequency, duration, name):
    print(f"\n--- Testing: {name} ---")
    print(f"Settings: {frequency}Hz, {duration}ms")
    print("Playing 5 ticks (1 second apart)...")
    
    for i in range(5):
        print(f"Tick {i+1}")
        winsound.Beep(frequency, duration)
        time.sleep(1)

if __name__ == "__main__":
    # 1. THIS IS YOUR CURRENT SETTING
    # Mid-range frequency, extremely short duration
    play_sequence(1000, 10, "Current Setting (Standard Tick)")

    # 2. Alternative: High Pitch (Mechanical Watch style)
    # Higher freq, even shorter duration
    # play_sequence(2500, 5, "Alternative: High Mechanical Click")

    # 3. Alternative: Low Pitch (Wall Clock style)
    # Lower freq, slightly longer duration
    # play_sequence(600, 20, "Alternative: Low Wall Clock Tock")
    
    print("\nTest Complete.")