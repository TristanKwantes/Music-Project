import random

# Define relative major/minor relationships
RELATIVE_KEYS = {
    # Major keys and their relative minors
    'C': 'Am', 'G': 'Em', 'D': 'Bm', 'A': 'F#m', 'E': 'C#m', 'B': 'G#m',
    'F': 'Dm', 'Bb': 'Gm', 'Eb': 'Cm', 'Ab': 'Fm', 'Db': 'Bbm', 'Gb': 'Ebm',
    'F#': 'D#m', 'C#': 'A#m',
    
    # Minor keys and their relative majors
    'Am': 'C', 'Em': 'G', 'Bm': 'D', 'F#m': 'A', 'C#m': 'E', 'G#m': 'B',
    'Dm': 'F', 'Gm': 'Bb', 'Cm': 'Eb', 'Fm': 'Ab', 'Bbm': 'Db', 'Ebm': 'Gb',
    'D#m': 'F#', 'A#m': 'C#'
}

# Parallel major/minor relationships (same root, different quality)
PARALLEL_KEYS = {
    # Major to minor
    'C': 'Cm', 'G': 'Gm', 'D': 'Dm', 'A': 'Am', 'E': 'Em', 'B': 'Bm',
    'F': 'Fm', 'Bb': 'Bbm', 'Eb': 'Ebm', 'Ab': 'Abm', 'Db': 'Dbm',
    
    # Minor to major
    'Cm': 'C', 'Gm': 'G', 'Dm': 'D', 'Am': 'A', 'Em': 'E', 'Bm': 'B',
    'Fm': 'F', 'Bbm': 'Bb', 'Ebm': 'Eb', 'Abm': 'Ab', 'Dbm': 'Db',
    'F#m': 'F#', 'C#m': 'C#', 'G#m': 'G#'
}

def is_major_key(key):
    """Check if a key is major (doesn't end with 'm')."""
    return not key.endswith('m')

def get_key_quality(key):
    """Return 'major' or 'minor'."""
    return 'major' if is_major_key(key) else 'minor'

def main():
    print("=" * 50)
    print("    RELATIVE KEYS PRACTICE")
    print("=" * 50)
    print("\nLearn relative and parallel key relationships!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    score = 0
    total = 0
    
    while True:
        question_type = random.choice(['relative', 'parallel'])
        
        if question_type == 'relative':
            # Pick a key with a relative
            key = random.choice(list(RELATIVE_KEYS.keys()))
            correct_answer = RELATIVE_KEYS[key]
            quality = get_key_quality(key)
            opposite_quality = 'minor' if quality == 'major' else 'major'
            
            print(f"\nQuestion: What is the relative {opposite_quality} of {key} {quality}?")
            print("(e.g., 'Am' for A minor, 'C' for C major)")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            if answer == correct_answer or answer.lower() == correct_answer.lower():
                print("✓ Correct!")
                print(f"   {key} and {correct_answer} share the same key signature!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct_answer}")
                print(f"   {key} and {correct_answer} share the same key signature!")
        
        else:  # parallel
            # Pick a key with a parallel
            key = random.choice(list(PARALLEL_KEYS.keys()))
            correct_answer = PARALLEL_KEYS[key]
            quality = get_key_quality(key)
            opposite_quality = 'minor' if quality == 'major' else 'major'
            
            print(f"\nQuestion: What is the parallel {opposite_quality} of {key} {quality}?")
            print("(Parallel keys share the same root note)")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            if answer == correct_answer or answer.lower() == correct_answer.lower():
                print("✓ Correct!")
                print(f"   {key} and {correct_answer} have the same tonic but different key signatures!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct_answer}")
                print(f"   {key} and {correct_answer} have the same tonic but different key signatures!")
        
        print(f"Score: {score}/{total} ({(score/total*100):.1f}%)")
    
    print("\n" + "=" * 50)
    print(f"Final Score: {score}/{total}")
    if total > 0:
        print(f"Accuracy: {(score/total*100):.1f}%")
    print("Thanks for practicing!")
    print("=" * 50)

if __name__ == "__main__":
    main()
