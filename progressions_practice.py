import random

# Define major scales
SCALES = {
    'C': ['C', 'D', 'E', 'F', 'G', 'A', 'B'],
    'G': ['G', 'A', 'B', 'C', 'D', 'E', 'F#'],
    'D': ['D', 'E', 'F#', 'G', 'A', 'B', 'C#'],
    'A': ['A', 'B', 'C#', 'D', 'E', 'F#', 'G#'],
    'E': ['E', 'F#', 'G#', 'A', 'B', 'C#', 'D#'],
    'F': ['F', 'G', 'A', 'Bb', 'C', 'D', 'E'],
    'Bb': ['Bb', 'C', 'D', 'Eb', 'F', 'G', 'A'],
    'Eb': ['Eb', 'F', 'G', 'Ab', 'Bb', 'C', 'D'],
}

# Diatonic chords in major keys (I, ii, iii, IV, V, vi, vii°)
CHORD_QUALITIES = ['', 'm', 'm', '', '', 'm', 'dim']
ROMAN_NUMERALS = ['I', 'ii', 'iii', 'IV', 'V', 'vi', 'vii°']

# Common progressions
COMMON_PROGRESSIONS = [
    {'name': 'I-IV-V', 'numerals': ['I', 'IV', 'V'], 'degrees': [1, 4, 5]},
    {'name': 'I-V-vi-IV', 'numerals': ['I', 'V', 'vi', 'IV'], 'degrees': [1, 5, 6, 4]},
    {'name': 'ii-V-I', 'numerals': ['ii', 'V', 'I'], 'degrees': [2, 5, 1]},
    {'name': 'I-vi-IV-V', 'numerals': ['I', 'vi', 'IV', 'V'], 'degrees': [1, 6, 4, 5]},
    {'name': 'I-IV-vi-V', 'numerals': ['I', 'IV', 'vi', 'V'], 'degrees': [1, 4, 6, 5]},
    {'name': 'vi-IV-I-V', 'numerals': ['vi', 'IV', 'I', 'V'], 'degrees': [6, 4, 1, 5]},
]

def get_chord_from_degree(key, degree):
    """Get the chord name for a scale degree in a key."""
    scale = SCALES[key]
    root_note = scale[degree - 1]
    quality = CHORD_QUALITIES[degree - 1]
    return f"{root_note}{quality}"

def get_progression_in_key(key, progression):
    """Get the actual chords for a progression in a given key."""
    return [get_chord_from_degree(key, degree) for degree in progression['degrees']]

def get_random_identify_progression():
    """Generate a question: identify the progression from chords."""
    key = random.choice(list(SCALES.keys()))
    progression = random.choice(COMMON_PROGRESSIONS)
    chords = get_progression_in_key(key, progression)
    
    return key, chords, progression['numerals']

def get_random_build_progression():
    """Generate a question: build a progression in a key."""
    key = random.choice(list(SCALES.keys()))
    progression = random.choice(COMMON_PROGRESSIONS)
    correct_chords = get_progression_in_key(key, progression)
    
    return key, progression['numerals'], correct_chords

def get_random_identify_chord_function():
    """Generate a question: what's the function of this chord in the key?"""
    key = random.choice(list(SCALES.keys()))
    degree = random.randint(1, 7)
    chord = get_chord_from_degree(key, degree)
    correct_numeral = ROMAN_NUMERALS[degree - 1]
    
    return key, chord, correct_numeral

def normalize_answer(answer):
    """Normalize user answer for comparison."""
    return answer.strip().upper().replace('°', 'DIM').replace('O', '')

def check_progression_answer(user_answer, correct_chords):
    """Check if user's progression answer matches."""
    # Parse answer (can be space or dash separated)
    user_chords = [c.strip() for c in user_answer.replace('-', ' ').split()]
    
    if len(user_chords) != len(correct_chords):
        return False
    
    # Normalize and compare
    for user, correct in zip(user_chords, correct_chords):
        if user.upper() != correct.upper():
            return False
    
    return True

def main():
    print("=" * 50)
    print("    CHORD PROGRESSIONS PRACTICE")
    print("=" * 50)
    print("\nLearn common chord progressions and functions!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    score = 0
    total = 0
    
    while True:
        question_type = random.choice(['identify_progression', 'build_progression', 'chord_function'])
        
        if question_type == 'identify_progression':
            key, chords, correct_numerals = get_random_identify_progression()
            chord_str = ' - '.join(chords)
            numeral_str = '-'.join(correct_numerals)
            
            print(f"\nQuestion: In {key} major, what progression is: {chord_str}?")
            print("(Use Roman numerals, e.g., 'I-IV-V' or 'ii-V-I')")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            # Normalize answer
            answer_normalized = answer.upper().replace(' ', '').replace('°', 'DIM')
            correct_normalized = numeral_str.upper().replace('°', 'DIM')
            
            if answer_normalized == correct_normalized:
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {numeral_str}")
        
        elif question_type == 'build_progression':
            key, numerals, correct_chords = get_random_build_progression()
            numeral_str = '-'.join(numerals)
            
            print(f"\nQuestion: What are the chords for {numeral_str} in {key} major?")
            print("(Enter chords separated by spaces or dashes, e.g., 'C F G')")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            if check_progression_answer(answer, correct_chords):
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {' - '.join(correct_chords)}")
        
        else:  # chord_function
            key, chord, correct_numeral = get_random_identify_chord_function()
            
            print(f"\nQuestion: In {key} major, what is the function of the {chord} chord?")
            print("(Answer with Roman numeral, e.g., 'I', 'V', 'vi')")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            answer_normalized = answer.upper().replace('°', 'DIM')
            correct_normalized = correct_numeral.replace('°', 'DIM')
            
            if answer_normalized == correct_normalized:
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct_numeral}")
        
        print(f"Score: {score}/{total} ({(score/total*100):.1f}%)")
    
    print("\n" + "=" * 50)
    print(f"Final Score: {score}/{total}")
    if total > 0:
        print(f"Accuracy: {(score/total*100):.1f}%")
    print("Thanks for practicing!")
    print("=" * 50)

if __name__ == "__main__":
    main()
