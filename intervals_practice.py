import random

# Define intervals with semitone distances
INTERVALS = [
    ('Minor 2nd', 1, 'm2'),
    ('Major 2nd', 2, 'M2'),
    ('Minor 3rd', 3, 'm3'),
    ('Major 3rd', 4, 'M3'),
    ('Perfect 4th', 5, 'P4'),
    ('Tritone', 6, 'TT'),
    ('Perfect 5th', 7, 'P5'),
    ('Minor 6th', 8, 'm6'),
    ('Major 6th', 9, 'M6'),
    ('Minor 7th', 10, 'm7'),
    ('Major 7th', 11, 'M7'),
    ('Octave', 12, 'P8'),
]

# Chromatic scale for calculations
CHROMATIC = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
ENHARMONIC = {
    'Db': 'C#', 'Eb': 'D#', 'Gb': 'F#', 'Ab': 'G#', 'Bb': 'A#',
    'C#': 'C#', 'D#': 'D#', 'F#': 'F#', 'G#': 'G#', 'A#': 'A#'
}

def normalize_note(note):
    """Convert flats to sharps for comparison."""
    return ENHARMONIC.get(note, note)

def get_note_at_interval(start_note, semitones):
    """Get the note that is 'semitones' away from start_note."""
    start_note = normalize_note(start_note)
    start_idx = CHROMATIC.index(start_note)
    end_idx = (start_idx + semitones) % 12
    return CHROMATIC[end_idx]

def get_interval_between_notes(note1, note2):
    """Calculate semitone distance between two notes."""
    note1 = normalize_note(note1)
    note2 = normalize_note(note2)
    idx1 = CHROMATIC.index(note1)
    idx2 = CHROMATIC.index(note2)
    return (idx2 - idx1) % 12

def get_random_identify_interval_question():
    """Given two notes, identify the interval."""
    start_note = random.choice(CHROMATIC)
    interval_name, semitones, abbrev = random.choice(INTERVALS)
    end_note = get_note_at_interval(start_note, semitones)
    
    return start_note, end_note, interval_name

def get_random_find_note_question():
    """Given a note and interval, find the target note."""
    start_note = random.choice(CHROMATIC)
    interval_name, semitones, abbrev = random.choice(INTERVALS)
    correct_note = get_note_at_interval(start_note, semitones)
    
    return start_note, interval_name, correct_note

def main():
    print("=" * 50)
    print("    INTERVAL RECOGNITION PRACTICE")
    print("=" * 50)
    print("\nPractice identifying intervals between notes!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    score = 0
    total = 0
    
    while True:
        question_type = random.choice(['identify', 'find_note'])
        
        if question_type == 'identify':
            note1, note2, correct_interval = get_random_identify_interval_question()
            print(f"\nQuestion: What interval is from {note1} to {note2}?")
            print("(e.g., 'Major 3rd', 'Perfect 5th', 'Minor 7th')")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            if answer.lower() == correct_interval.lower():
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct_interval}")
        
        else:  # find_note
            start, interval, correct_note = get_random_find_note_question()
            print(f"\nQuestion: What note is a {interval} above {start}?")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            # Normalize both answers for comparison
            if normalize_note(answer.upper()) == normalize_note(correct_note):
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct_note}")
        
        print(f"Score: {score}/{total} ({(score/total*100):.1f}%)")
    
    print("\n" + "=" * 50)
    print(f"Final Score: {score}/{total}")
    if total > 0:
        print(f"Accuracy: {(score/total*100):.1f}%")
    print("Thanks for practicing!")
    print("=" * 50)

if __name__ == "__main__":
    main()
