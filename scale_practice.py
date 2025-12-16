import random

# Define major scales with their notes
SCALES = {
    'C': ['C', 'D', 'E', 'F', 'G', 'A', 'B'],
    'D': ['D', 'E', 'F#', 'G', 'A', 'B', 'C#'],
    'E': ['E', 'F#', 'G#', 'A', 'B', 'C#', 'D#'],
    'F': ['F', 'G', 'A', 'Bb', 'C', 'D', 'E'],
    'G': ['G', 'A', 'B', 'C', 'D', 'E', 'F#'],
    'A': ['A', 'B', 'C#', 'D', 'E', 'F#', 'G#'],
    'B': ['B', 'C#', 'D#', 'E', 'F#', 'G#', 'A#'],
    'Db': ['Db', 'Eb', 'F', 'Gb', 'Ab', 'Bb', 'C'],
    'Eb': ['Eb', 'F', 'G', 'Ab', 'Bb', 'C', 'D'],
    'Gb': ['Gb', 'Ab', 'Bb', 'Cb', 'Db', 'Eb', 'F'],
    'Ab': ['Ab', 'Bb', 'C', 'Db', 'Eb', 'F', 'G'],
    'Bb': ['Bb', 'C', 'D', 'Eb', 'F', 'G', 'A'],
}

# Define positions with ordinal names
POSITIONS = [
    ('first', 1),
    ('second', 2),
    ('third', 3),
    ('fourth', 4),
    ('fifth', 5),
    ('sixth', 6),
    ('seventh', 7)
]

def get_random_question():
    """Generate a random scale question."""
    scale_name = random.choice(list(SCALES.keys()))
    position_name, position_index = random.choice(POSITIONS)
    
    correct_answer = SCALES[scale_name][position_index - 1]
    
    return scale_name, position_name, position_index, correct_answer

def main():
    print("=" * 50)
    print("    GUITAR SCALE PRACTICE")
    print("=" * 50)
    print("\nPractice your knowledge of major scales!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    score = 0
    total = 0
    
    while True:
        scale, position_name, position_idx, correct = get_random_question()
        
        print(f"\nQuestion: What is the {position_name} note of the {scale} major scale?")
        answer = input("Your answer: ").strip()
        
        if answer.lower() in ['quit', 'exit']:
            break
        
        total += 1
        
        # Check answer (case-insensitive)
        if answer.upper() == correct.upper():
            print("✓ Correct!")
            score += 1
        else:
            print(f"✗ Incorrect. The correct answer is: {correct}")
        
        print(f"Score: {score}/{total} ({(score/total*100):.1f}%)")
    
    print("\n" + "=" * 50)
    print(f"Final Score: {score}/{total}")
    if total > 0:
        print(f"Accuracy: {(score/total*100):.1f}%")
    print("Thanks for practicing!")
    print("=" * 50)

if __name__ == "__main__":
    main()
