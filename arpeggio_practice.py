import random

# Chromatic scale
CHROMATIC = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

# Arpeggio formulas (intervals from root)
ARPEGGIO_TYPES = {
    'major': {
        'name': 'Major',
        'intervals': [0, 4, 7],
        'degrees': ['Root', '3rd', '5th']
    },
    'minor': {
        'name': 'Minor',
        'intervals': [0, 3, 7],
        'degrees': ['Root', 'b3rd', '5th']
    },
    'diminished': {
        'name': 'Diminished',
        'intervals': [0, 3, 6],
        'degrees': ['Root', 'b3rd', 'b5th']
    },
    'augmented': {
        'name': 'Augmented',
        'intervals': [0, 4, 8],
        'degrees': ['Root', '3rd', '#5th']
    },
    'major7': {
        'name': 'Major 7th',
        'intervals': [0, 4, 7, 11],
        'degrees': ['Root', '3rd', '5th', '7th']
    },
    'minor7': {
        'name': 'Minor 7th',
        'intervals': [0, 3, 7, 10],
        'degrees': ['Root', 'b3rd', '5th', 'b7th']
    },
    'dominant7': {
        'name': 'Dominant 7th',
        'intervals': [0, 4, 7, 10],
        'degrees': ['Root', '3rd', '5th', 'b7th']
    },
}

# Enharmonic equivalents
NOTE_ALTERNATIVES = {
    'C#': ['C#', 'Db'], 'D#': ['D#', 'Eb'], 'F#': ['F#', 'Gb'],
    'G#': ['G#', 'Ab'], 'A#': ['A#', 'Bb']
}

def get_arpeggio_notes(root, arpeggio_type):
    """Build an arpeggio from root note and type."""
    root_idx = CHROMATIC.index(root)
    intervals = ARPEGGIO_TYPES[arpeggio_type]['intervals']
    notes = [CHROMATIC[(root_idx + interval) % 12] for interval in intervals]
    return notes

def format_arpeggio_name(root, arpeggio_type):
    """Format arpeggio name for display."""
    if arpeggio_type == 'major':
        return f"{root} major"
    elif arpeggio_type == 'minor':
        return f"{root} minor"
    elif arpeggio_type == 'diminished':
        return f"{root} diminished"
    elif arpeggio_type == 'augmented':
        return f"{root} augmented"
    elif arpeggio_type == 'major7':
        return f"{root} major 7th"
    elif arpeggio_type == 'minor7':
        return f"{root} minor 7th"
    elif arpeggio_type == 'dominant7':
        return f"{root} dominant 7th"

def normalize_note(note):
    """Normalize note for comparison."""
    for key, alternatives in NOTE_ALTERNATIVES.items():
        if note.upper() in [alt.upper() for alt in alternatives]:
            return key
    return note.upper()

def check_arpeggio_answer(user_answer, correct_notes):
    """Check if user's arpeggio answer matches correct notes."""
    # Parse user answer (comma or space separated)
    user_notes = [n.strip() for n in user_answer.replace(',', ' ').split()]
    
    if len(user_notes) != len(correct_notes):
        return False
    
    # Normalize all notes
    normalized_user = [normalize_note(n) for n in user_notes]
    normalized_correct = [normalize_note(n) for n in correct_notes]
    
    # Check if they match in order
    return normalized_user == normalized_correct

def get_random_build_arpeggio_question():
    """Generate a question: build this arpeggio."""
    root = random.choice(CHROMATIC)
    arpeggio_type = random.choice(list(ARPEGGIO_TYPES.keys()))
    arpeggio_name = format_arpeggio_name(root, arpeggio_type)
    correct_notes = get_arpeggio_notes(root, arpeggio_type)
    
    return arpeggio_name, correct_notes, ARPEGGIO_TYPES[arpeggio_type]['degrees']

def get_random_identify_arpeggio_question():
    """Generate a question: identify the arpeggio type."""
    root = random.choice(CHROMATIC)
    arpeggio_type = random.choice(list(ARPEGGIO_TYPES.keys()))
    notes = get_arpeggio_notes(root, arpeggio_type)
    correct_name = ARPEGGIO_TYPES[arpeggio_type]['name']
    
    return root, notes, correct_name

def main():
    print("=" * 50)
    print("    ARPEGGIO PRACTICE")
    print("=" * 50)
    print("\nPractice building and identifying arpeggios!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    score = 0
    total = 0
    
    while True:
        question_type = random.choice(['build', 'identify'])
        
        if question_type == 'build':
            arpeggio_name, correct_notes, degrees = get_random_build_arpeggio_question()
            
            print(f"\nQuestion: What notes are in a {arpeggio_name} arpeggio?")
            print("(Enter notes in order, separated by spaces, e.g., 'C E G')")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            if check_arpeggio_answer(answer, correct_notes):
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {' - '.join(correct_notes)}")
                print(f"   Degrees: {', '.join(degrees)}")
        
        else:  # identify
            root, notes, correct_name = get_random_identify_arpeggio_question()
            notes_str = ' - '.join(notes)
            
            print(f"\nQuestion: The notes {notes_str} form what type of {root} arpeggio?")
            print("(e.g., 'Major', 'Minor', 'Dominant 7th')")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            # Normalize for comparison
            answer_normalized = answer.lower().replace('7th', '7').replace('seventh', '7')
            correct_normalized = correct_name.lower().replace('7th', '7').replace('seventh', '7')
            
            if answer_normalized == correct_normalized:
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct_name}")
        
        print(f"Score: {score}/{total} ({(score/total*100):.1f}%)")
    
    print("\n" + "=" * 50)
    print(f"Final Score: {score}/{total}")
    if total > 0:
        print(f"Accuracy: {(score/total*100):.1f}%")
    print("Thanks for practicing!")
    print("=" * 50)

if __name__ == "__main__":
    main()
