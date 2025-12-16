import random

# Standard tuning: E A D G B E (low to high)
STANDARD_TUNING = ['E', 'A', 'D', 'G', 'B', 'E']
STRING_NAMES = ['6th (low E)', '5th (A)', '4th (D)', '3rd (G)', '2nd (B)', '1st (high E)']

# Chromatic scale
CHROMATIC = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

# Enharmonic equivalents
ENHARMONIC = {
    'Db': 'C#', 'Eb': 'D#', 'Gb': 'F#', 'Ab': 'G#', 'Bb': 'A#',
    'C#': 'C#', 'D#': 'D#', 'F#': 'F#', 'G#': 'G#', 'A#': 'A#'
}

def normalize_note(note):
    """Convert flats to sharps for comparison."""
    return ENHARMONIC.get(note, note)

def get_note_at_fret(string_num, fret):
    """Get the note at a specific string and fret (0-indexed string)."""
    open_note = STANDARD_TUNING[string_num]
    open_idx = CHROMATIC.index(open_note)
    note_idx = (open_idx + fret) % 12
    return CHROMATIC[note_idx]

def find_note_on_string(note, string_num):
    """Find all fret positions of a note on a specific string (up to 12th fret)."""
    note = normalize_note(note)
    positions = []
    for fret in range(13):
        if normalize_note(get_note_at_fret(string_num, fret)) == note:
            positions.append(fret)
    return positions

def get_all_positions_of_note(note):
    """Find all positions of a note on the fretboard (up to 12th fret)."""
    note = normalize_note(note)
    positions = []
    for string_num in range(6):
        for fret in range(13):
            if normalize_note(get_note_at_fret(string_num, fret)) == note:
                positions.append((string_num, fret))
    return positions

def get_random_fret_to_note_question():
    """Generate a question: what note is at this fret?"""
    string_num = random.randint(0, 5)
    fret = random.randint(0, 12)
    correct_note = get_note_at_fret(string_num, fret)
    
    return string_num, fret, correct_note

def get_random_note_to_fret_question():
    """Generate a question: where is this note on this string?"""
    note = random.choice(CHROMATIC)
    string_num = random.randint(0, 5)
    correct_frets = find_note_on_string(note, string_num)
    
    return note, string_num, correct_frets

def get_random_find_octave_question():
    """Generate a question: find an octave of this note."""
    string_num = random.randint(0, 4)  # Don't start on high E
    fret = random.randint(0, 5)  # Lower frets so octave is reachable
    note = get_note_at_fret(string_num, fret)
    
    # Find octave positions (same note, different positions)
    all_positions = get_all_positions_of_note(note)
    # Remove the starting position
    octave_positions = [(s, f) for s, f in all_positions if s != string_num or f != fret]
    
    return string_num, fret, note, octave_positions

def main():
    print("=" * 50)
    print("    FRETBOARD NAVIGATION PRACTICE")
    print("=" * 50)
    print("\nMaster the guitar fretboard!")
    print("Standard tuning: E-A-D-G-B-E")
    print("Type 'quit' or 'exit' to stop.\n")
    
    score = 0
    total = 0
    
    while True:
        question_type = random.choice(['fret_to_note', 'note_to_fret', 'find_octave'])
        
        if question_type == 'fret_to_note':
            string_num, fret, correct_note = get_random_fret_to_note_question()
            string_name = STRING_NAMES[string_num]
            
            if fret == 0:
                print(f"\nQuestion: What is the open note on the {string_name} string?")
            else:
                print(f"\nQuestion: What note is at fret {fret} on the {string_name} string?")
            
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            if normalize_note(answer.upper()) == normalize_note(correct_note):
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct_note}")
        
        elif question_type == 'note_to_fret':
            note, string_num, correct_frets = get_random_note_to_fret_question()
            string_name = STRING_NAMES[string_num]
            
            print(f"\nQuestion: What fret(s) is the note {note} on the {string_name} string?")
            print("(If multiple, enter any one. Range: 0-12)")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            try:
                fret_answer = int(answer)
                if fret_answer in correct_frets:
                    print("✓ Correct!")
                    if len(correct_frets) > 1:
                        print(f"   (Also found at: {', '.join(map(str, correct_frets))})")
                    score += 1
                else:
                    print(f"✗ Incorrect. The correct answer(s): {', '.join(map(str, correct_frets))}")
            except ValueError:
                print(f"✗ Invalid input. The correct answer(s): {', '.join(map(str, correct_frets))}")
        
        else:  # find_octave
            string_num, fret, note, octave_positions = get_random_find_octave_question()
            string_name = STRING_NAMES[string_num]
            
            print(f"\nQuestion: The note {note} is at fret {fret} on the {string_name} string.")
            print(f"Find an octave of {note} elsewhere on the fretboard.")
            print("(Format: 'string fret', e.g., '3 5' for 3rd string, 5th fret)")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            try:
                parts = answer.split()
                if len(parts) == 2:
                    user_string = int(parts[0]) - 1  # Convert to 0-indexed
                    user_fret = int(parts[1])
                    
                    if (user_string, user_fret) in octave_positions:
                        print("✓ Correct! That's an octave!")
                        score += 1
                    else:
                        print(f"✗ Incorrect. Some valid octave positions:")
                        for s, f in octave_positions[:3]:  # Show first 3
                            print(f"   String {s+1}, Fret {f}")
                else:
                    print("✗ Invalid format. Use 'string fret' format.")
                    print(f"   Some valid octave positions:")
                    for s, f in octave_positions[:3]:
                        print(f"   String {s+1}, Fret {f}")
            except (ValueError, IndexError):
                print("✗ Invalid input format. Use 'string fret' format.")
        
        print(f"Score: {score}/{total} ({(score/total*100):.1f}%)")
    
    print("\n" + "=" * 50)
    print(f"Final Score: {score}/{total}")
    if total > 0:
        print(f"Accuracy: {(score/total*100):.1f}%")
    print("Thanks for practicing!")
    print("=" * 50)

if __name__ == "__main__":
    main()
