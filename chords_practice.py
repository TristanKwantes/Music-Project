import random

# Define chord formulas (intervals from root)
CHORD_TYPES = {
    'major': {
        'name': 'Major',
        'intervals': [0, 4, 7],
        'note_names': ['Root', 'Major 3rd', 'Perfect 5th']
    },
    'minor': {
        'name': 'Minor',
        'intervals': [0, 3, 7],
        'note_names': ['Root', 'Minor 3rd', 'Perfect 5th']
    },
    'diminished': {
        'name': 'Diminished',
        'intervals': [0, 3, 6],
        'note_names': ['Root', 'Minor 3rd', 'Diminished 5th']
    },
    'augmented': {
        'name': 'Augmented',
        'intervals': [0, 4, 8],
        'note_names': ['Root', 'Major 3rd', 'Augmented 5th']
    },
    'major7': {
        'name': 'Major 7th',
        'intervals': [0, 4, 7, 11],
        'note_names': ['Root', 'Major 3rd', 'Perfect 5th', 'Major 7th']
    },
    'minor7': {
        'name': 'Minor 7th',
        'intervals': [0, 3, 7, 10],
        'note_names': ['Root', 'Minor 3rd', 'Perfect 5th', 'Minor 7th']
    },
    'dominant7': {
        'name': 'Dominant 7th',
        'intervals': [0, 4, 7, 10],
        'note_names': ['Root', 'Major 3rd', 'Perfect 5th', 'Minor 7th']
    },
    'minor7b5': {
        'name': 'Minor 7th ♭5 (Half-Diminished)',
        'intervals': [0, 3, 6, 10],
        'note_names': ['Root', 'Minor 3rd', 'Diminished 5th', 'Minor 7th']
    },
    'diminished7': {
        'name': 'Diminished 7th',
        'intervals': [0, 3, 6, 9],
        'note_names': ['Root', 'Minor 3rd', 'Diminished 5th', 'Diminished 7th']
    },
}

# Chromatic scale
CHROMATIC = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

# Alternative note names for display
NOTE_ALTERNATIVES = {
    'C#': ['C#', 'Db'], 'D#': ['D#', 'Eb'], 'F#': ['F#', 'Gb'],
    'G#': ['G#', 'Ab'], 'A#': ['A#', 'Bb']
}

def get_chord_notes(root, chord_type):
    """Build a chord from root note and chord type."""
    root_idx = CHROMATIC.index(root)
    intervals = CHORD_TYPES[chord_type]['intervals']
    notes = [CHROMATIC[(root_idx + interval) % 12] for interval in intervals]
    return notes

def format_chord_name(root, chord_type):
    """Format chord name for display."""
    if chord_type == 'major':
        return root
    elif chord_type == 'minor':
        return f"{root}m"
    elif chord_type == 'diminished':
        return f"{root}dim"
    elif chord_type == 'augmented':
        return f"{root}aug"
    elif chord_type == 'major7':
        return f"{root}maj7"
    elif chord_type == 'minor7':
        return f"{root}m7"
    elif chord_type == 'dominant7':
        return f"{root}7"
    elif chord_type == 'minor7b5':
        return f"{root}m7♭5"
    elif chord_type == 'diminished7':
        return f"{root}dim7"

def normalize_note(note):
    """Normalize note for comparison."""
    for key, alternatives in NOTE_ALTERNATIVES.items():
        if note.upper() in [alt.upper() for alt in alternatives]:
            return key
    return note.upper()

def check_chord_answer(user_answer, correct_notes):
    """Check if user's chord answer matches correct notes."""
    # Parse user answer (comma or space separated)
    user_notes = [n.strip() for n in user_answer.replace(',', ' ').split()]
    
    if len(user_notes) != len(correct_notes):
        return False
    
    # Normalize all notes
    normalized_user = [normalize_note(n) for n in user_notes]
    normalized_correct = [normalize_note(n) for n in correct_notes]
    
    # Check if sets match (order doesn't matter)
    return set(normalized_user) == set(normalized_correct)

def main():
    print("=" * 50)
    print("    CHORD CONSTRUCTION PRACTICE")
    print("=" * 50)
    print("\nBuild chords and learn their structures!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    score = 0
    total = 0
    
    while True:
        # Random chord
        root = random.choice(CHROMATIC)
        chord_type = random.choice(list(CHORD_TYPES.keys()))
        chord_name = format_chord_name(root, chord_type)
        correct_notes = get_chord_notes(root, chord_type)
        
        print(f"\nQuestion: What notes are in a {chord_name} chord?")
        print("(Enter notes separated by spaces or commas, e.g., 'C E G')")
        answer = input("Your answer: ").strip()
        
        if answer.lower() in ['quit', 'exit']:
            break
        
        total += 1
        
        if check_chord_answer(answer, correct_notes):
            print("✓ Correct!")
            score += 1
        else:
            print(f"✗ Incorrect. The correct answer is: {' - '.join(correct_notes)}")
            print(f"   ({CHORD_TYPES[chord_type]['name']}: {', '.join(CHORD_TYPES[chord_type]['note_names'])})")
        
        print(f"Score: {score}/{total} ({(score/total*100):.1f}%)")
    
    print("\n" + "=" * 50)
    print(f"Final Score: {score}/{total}")
    if total > 0:
        print(f"Accuracy: {(score/total*100):.1f}%")
    print("Thanks for practicing!")
    print("=" * 50)

if __name__ == "__main__":
    main()
