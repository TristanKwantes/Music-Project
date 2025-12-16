import subprocess
import sys

def main():
    print("=" * 60)
    print("    GUITAR PRACTICE EXERCISES")
    print("=" * 60)
    print("\nChoose an exercise:")
    print(" 1. Scale Practice - Identify notes in major scales")
    print(" 2. Modes Practice - Learn modes and their relationships")
    print(" 3. Interval Recognition - Practice intervals between notes")
    print(" 4. Chord Construction - Build and identify chords")
    print(" 5. Circle of Fifths - Navigate key relationships")
    print(" 6. Relative Keys - Learn relative and parallel keys")
    print(" 7. Chord Progressions - Master common progressions")
    print(" 8. Fretboard Navigation - Learn the fretboard")
    print(" 9. Scale Degrees - Understand scale degree functions")
    print("10. Arpeggio Practice - Build and identify arpeggios")
    print("11. Key Signatures - Master key signature recognition")
    print("12. Exit")
    print("=" * 60)
    
    exercises = {
        '1': ('scale_practice.py', 'Scale Practice'),
        '2': ('modes_practice.py', 'Modes Practice'),
        '3': ('intervals_practice.py', 'Interval Recognition'),
        '4': ('chords_practice.py', 'Chord Construction'),
        '5': ('circle_of_fifths_practice.py', 'Circle of Fifths'),
        '6': ('relative_keys_practice.py', 'Relative Keys'),
        '7': ('progressions_practice.py', 'Chord Progressions'),
        '8': ('fretboard_practice.py', 'Fretboard Navigation'),
        '9': ('scale_degrees_practice.py', 'Scale Degrees'),
        '10': ('arpeggio_practice.py', 'Arpeggio Practice'),
        '11': ('key_signatures_practice.py', 'Key Signatures'),
    }
    
    while True:
        choice = input("\nEnter your choice (1-12): ").strip()
        
        if choice in exercises:
            filename, name = exercises[choice]
            print(f"\nStarting {name}...\n")
            subprocess.run([sys.executable, filename])
            print("\nReturning to main menu...")
        
        elif choice == '12':
            print("\nGoodbye! Keep practicing! 🎸")
            break
        
        else:
            print("Invalid choice. Please enter a number between 1 and 12.")

if __name__ == "__main__":
    main()
