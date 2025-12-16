import random

# Circle of fifths (clockwise)
CIRCLE_OF_FIFTHS = ['C', 'G', 'D', 'A', 'E', 'B', 'F#', 'C#', 'G#', 'D#', 'A#', 'F']

# Number of sharps/flats in each key
KEY_SIGNATURES = {
    'C': {'sharps': 0, 'flats': 0, 'accidentals': []},
    'G': {'sharps': 1, 'flats': 0, 'accidentals': ['F#']},
    'D': {'sharps': 2, 'flats': 0, 'accidentals': ['F#', 'C#']},
    'A': {'sharps': 3, 'flats': 0, 'accidentals': ['F#', 'C#', 'G#']},
    'E': {'sharps': 4, 'flats': 0, 'accidentals': ['F#', 'C#', 'G#', 'D#']},
    'B': {'sharps': 5, 'flats': 0, 'accidentals': ['F#', 'C#', 'G#', 'D#', 'A#']},
    'F#': {'sharps': 6, 'flats': 0, 'accidentals': ['F#', 'C#', 'G#', 'D#', 'A#', 'E#']},
    'C#': {'sharps': 7, 'flats': 0, 'accidentals': ['F#', 'C#', 'G#', 'D#', 'A#', 'E#', 'B#']},
    'F': {'sharps': 0, 'flats': 1, 'accidentals': ['Bb']},
    'Bb': {'sharps': 0, 'flats': 2, 'accidentals': ['Bb', 'Eb']},
    'Eb': {'sharps': 0, 'flats': 3, 'accidentals': ['Bb', 'Eb', 'Ab']},
    'Ab': {'sharps': 0, 'flats': 4, 'accidentals': ['Bb', 'Eb', 'Ab', 'Db']},
    'Db': {'sharps': 0, 'flats': 5, 'accidentals': ['Bb', 'Eb', 'Ab', 'Db', 'Gb']},
    'Gb': {'sharps': 0, 'flats': 6, 'accidentals': ['Bb', 'Eb', 'Ab', 'Db', 'Gb', 'Cb']},
}

# Enharmonic equivalents
ENHARMONIC_KEYS = {
    'F#': 'Gb', 'Gb': 'F#',
    'C#': 'Db', 'Db': 'C#',
    'G#': 'Ab', 'Ab': 'G#',
    'D#': 'Eb', 'Eb': 'D#',
    'A#': 'Bb', 'Bb': 'A#',
}

def get_key_steps_away(start_key, steps, direction='clockwise'):
    """Get the key that is 'steps' away in the circle of fifths."""
    try:
        start_idx = CIRCLE_OF_FIFTHS.index(start_key)
    except ValueError:
        # Try enharmonic equivalent
        if start_key in ENHARMONIC_KEYS:
            start_idx = CIRCLE_OF_FIFTHS.index(ENHARMONIC_KEYS[start_key])
        else:
            return None
    
    if direction == 'clockwise':
        end_idx = (start_idx + steps) % 12
    else:  # counterclockwise
        end_idx = (start_idx - steps) % 12
    
    return CIRCLE_OF_FIFTHS[end_idx]

def get_random_navigation_question():
    """Generate a question about navigating the circle of fifths."""
    start_key = random.choice(CIRCLE_OF_FIFTHS[:6])  # Use simpler keys
    steps = random.randint(1, 5)
    direction = random.choice(['clockwise', 'counterclockwise'])
    
    correct_key = get_key_steps_away(start_key, steps, direction)
    
    direction_word = "clockwise" if direction == "clockwise" else "counterclockwise"
    return start_key, steps, direction_word, correct_key

def get_random_sharps_flats_question():
    """Generate a question about sharps/flats in a key."""
    key = random.choice(list(KEY_SIGNATURES.keys()))
    sig = KEY_SIGNATURES[key]
    
    if sig['sharps'] > 0:
        return key, 'sharps', sig['sharps'], sig['accidentals']
    elif sig['flats'] > 0:
        return key, 'flats', sig['flats'], sig['accidentals']
    else:
        return key, 'neither', 0, []

def get_random_key_from_accidentals():
    """Generate a question: which key has X sharps/flats?"""
    # Filter out extreme keys
    simple_keys = {k: v for k, v in KEY_SIGNATURES.items() 
                   if k in ['C', 'G', 'D', 'A', 'E', 'B', 'F', 'Bb', 'Eb', 'Ab']}
    
    key = random.choice(list(simple_keys.keys()))
    sig = simple_keys[key]
    
    if sig['sharps'] > 0:
        return sig['sharps'], 'sharps', key
    elif sig['flats'] > 0:
        return sig['flats'], 'flats', key
    else:
        return 0, 'neither', 'C'

def main():
    print("=" * 50)
    print("    CIRCLE OF FIFTHS PRACTICE")
    print("=" * 50)
    print("\nMaster the circle of fifths and key signatures!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    score = 0
    total = 0
    
    while True:
        question_type = random.choice(['navigation', 'count_accidentals', 'find_key'])
        
        if question_type == 'navigation':
            start, steps, direction, correct = get_random_navigation_question()
            print(f"\nQuestion: What key is {steps} step{'s' if steps > 1 else ''} {direction} from {start}?")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            # Check answer (including enharmonic)
            if answer.upper() == correct.upper() or \
               (answer.upper() in ENHARMONIC_KEYS and ENHARMONIC_KEYS[answer.upper()] == correct):
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct}")
        
        elif question_type == 'count_accidentals':
            key, acc_type, count, accidentals = get_random_sharps_flats_question()
            
            if acc_type == 'neither':
                print(f"\nQuestion: How many sharps or flats are in {key} major?")
                answer = input("Your answer: ").strip()
                
                if answer.lower() in ['quit', 'exit']:
                    break
                
                total += 1
                
                if answer == '0' or answer.lower() in ['none', 'zero']:
                    print("✓ Correct!")
                    score += 1
                else:
                    print(f"✗ Incorrect. The correct answer is: 0 (no sharps or flats)")
            else:
                print(f"\nQuestion: How many {acc_type} are in {key} major?")
                answer = input("Your answer: ").strip()
                
                if answer.lower() in ['quit', 'exit']:
                    break
                
                total += 1
                
                if answer == str(count):
                    print("✓ Correct!")
                    print(f"   The {acc_type} are: {', '.join(accidentals)}")
                    score += 1
                else:
                    print(f"✗ Incorrect. The correct answer is: {count}")
                    print(f"   The {acc_type} are: {', '.join(accidentals)}")
        
        else:  # find_key
            count, acc_type, correct_key = get_random_key_from_accidentals()
            
            if count == 0:
                print(f"\nQuestion: Which major key has no sharps or flats?")
            else:
                print(f"\nQuestion: Which major key has {count} {acc_type}?")
            
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            if answer.upper() == correct_key.upper():
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct_key}")
        
        print(f"Score: {score}/{total} ({(score/total*100):.1f}%)")
    
    print("\n" + "=" * 50)
    print(f"Final Score: {score}/{total}")
    if total > 0:
        print(f"Accuracy: {(score/total*100):.1f}%")
    print("Thanks for practicing!")
    print("=" * 50)

if __name__ == "__main__":
    main()
