import random

# Key signatures for major keys
KEY_SIGNATURES_MAJOR = {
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

# Key signatures for minor keys (natural minor)
KEY_SIGNATURES_MINOR = {
    'Am': {'sharps': 0, 'flats': 0, 'accidentals': []},
    'Em': {'sharps': 1, 'flats': 0, 'accidentals': ['F#']},
    'Bm': {'sharps': 2, 'flats': 0, 'accidentals': ['F#', 'C#']},
    'F#m': {'sharps': 3, 'flats': 0, 'accidentals': ['F#', 'C#', 'G#']},
    'C#m': {'sharps': 4, 'flats': 0, 'accidentals': ['F#', 'C#', 'G#', 'D#']},
    'G#m': {'sharps': 5, 'flats': 0, 'accidentals': ['F#', 'C#', 'G#', 'D#', 'A#']},
    'D#m': {'sharps': 6, 'flats': 0, 'accidentals': ['F#', 'C#', 'G#', 'D#', 'A#', 'E#']},
    'Dm': {'sharps': 0, 'flats': 1, 'accidentals': ['Bb']},
    'Gm': {'sharps': 0, 'flats': 2, 'accidentals': ['Bb', 'Eb']},
    'Cm': {'sharps': 0, 'flats': 3, 'accidentals': ['Bb', 'Eb', 'Ab']},
    'Fm': {'sharps': 0, 'flats': 4, 'accidentals': ['Bb', 'Eb', 'Ab', 'Db']},
    'Bbm': {'sharps': 0, 'flats': 5, 'accidentals': ['Bb', 'Eb', 'Ab', 'Db', 'Gb']},
    'Ebm': {'sharps': 0, 'flats': 6, 'accidentals': ['Bb', 'Eb', 'Ab', 'Db', 'Gb', 'Cb']},
}

# Combine for lookup
ALL_KEY_SIGNATURES = {**KEY_SIGNATURES_MAJOR, **KEY_SIGNATURES_MINOR}

def get_key_quality(key):
    """Return 'major' or 'minor'."""
    return 'minor' if key.endswith('m') else 'major'

def get_random_count_accidentals_question():
    """Generate a question: how many sharps/flats in this key?"""
    # Use simpler keys
    simple_keys = ['C', 'G', 'D', 'A', 'E', 'F', 'Bb', 'Eb', 'Am', 'Em', 'Dm', 'Gm']
    key = random.choice(simple_keys)
    sig = ALL_KEY_SIGNATURES[key]
    quality = get_key_quality(key)
    
    if sig['sharps'] > 0:
        return key, quality, 'sharps', sig['sharps'], sig['accidentals']
    elif sig['flats'] > 0:
        return key, quality, 'flats', sig['flats'], sig['accidentals']
    else:
        return key, quality, 'neither', 0, []

def get_random_find_key_from_count():
    """Generate a question: which key has X sharps/flats?"""
    # Simple keys only
    simple_keys = {
        'C': KEY_SIGNATURES_MAJOR['C'], 'G': KEY_SIGNATURES_MAJOR['G'],
        'D': KEY_SIGNATURES_MAJOR['D'], 'A': KEY_SIGNATURES_MAJOR['A'],
        'E': KEY_SIGNATURES_MAJOR['E'], 'F': KEY_SIGNATURES_MAJOR['F'],
        'Bb': KEY_SIGNATURES_MAJOR['Bb'], 'Eb': KEY_SIGNATURES_MAJOR['Eb'],
    }
    
    key = random.choice(list(simple_keys.keys()))
    sig = simple_keys[key]
    
    if sig['sharps'] > 0:
        return sig['sharps'], 'sharps', key
    elif sig['flats'] > 0:
        return sig['flats'], 'flats', key
    else:
        return 0, 'neither', 'C'

def get_random_identify_accidentals():
    """Generate a question: what are the sharps/flats in this key?"""
    simple_keys = ['G', 'D', 'A', 'F', 'Bb', 'Eb']
    key = random.choice(simple_keys)
    sig = KEY_SIGNATURES_MAJOR[key]
    quality = get_key_quality(key)
    
    return key, quality, sig['accidentals']

def main():
    print("=" * 50)
    print("    KEY SIGNATURE RECOGNITION")
    print("=" * 50)
    print("\nMaster key signatures!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    score = 0
    total = 0
    
    while True:
        question_type = random.choice(['count', 'find_key', 'identify_accidentals'])
        
        if question_type == 'count':
            key, quality, acc_type, count, accidentals = get_random_count_accidentals_question()
            
            if acc_type == 'neither':
                print(f"\nQuestion: How many sharps or flats are in {key} {quality}?")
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
                print(f"\nQuestion: How many {acc_type} are in {key} {quality}?")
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
        
        elif question_type == 'find_key':
            count, acc_type, correct_key = get_random_find_key_from_count()
            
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
        
        else:  # identify_accidentals
            key, quality, correct_accidentals = get_random_identify_accidentals()
            acc_type = 'sharps' if '#' in correct_accidentals[0] else 'flats'
            
            print(f"\nQuestion: What are the {acc_type} in {key} {quality}?")
            print("(Enter notes separated by spaces or commas, e.g., 'F# C#')")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            # Parse answer
            user_accidentals = [a.strip() for a in answer.replace(',', ' ').split()]
            
            # Normalize for comparison
            user_set = set(a.upper() for a in user_accidentals)
            correct_set = set(a.upper() for a in correct_accidentals)
            
            if user_set == correct_set:
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {', '.join(correct_accidentals)}")
        
        print(f"Score: {score}/{total} ({(score/total*100):.1f}%)")
    
    print("\n" + "=" * 50)
    print(f"Final Score: {score}/{total}")
    if total > 0:
        print(f"Accuracy: {(score/total*100):.1f}%")
    print("Thanks for practicing!")
    print("=" * 50)

if __name__ == "__main__":
    main()
