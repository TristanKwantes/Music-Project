import random

# Define modes for each scale degree
MODES = [
    ('Ionian', 1),
    ('Dorian', 2),
    ('Phrygian', 3),
    ('Lydian', 4),
    ('Mixolydian', 5),
    ('Aeolian', 6),
    ('Locrian', 7)
]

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

def get_random_note_to_mode_question():
    """Generate a question: given a scale and note, what mode is it?"""
    scale_name = random.choice(list(SCALES.keys()))
    mode_name, mode_degree = random.choice(MODES)
    
    # The note that corresponds to this mode
    note = SCALES[scale_name][mode_degree - 1]
    
    return scale_name, note, mode_name

def get_random_mode_to_note_question():
    """Generate a question: given a scale and mode, what note is it?"""
    scale_name = random.choice(list(SCALES.keys()))
    mode_name, mode_degree = random.choice(MODES)
    
    # The note that corresponds to this mode
    correct_note = SCALES[scale_name][mode_degree - 1]
    
    return scale_name, mode_name, correct_note

def main():
    print("=" * 50)
    print("    GUITAR MODES PRACTICE")
    print("=" * 50)
    print("\nPractice your knowledge of modes!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    score = 0
    total = 0
    
    while True:
        # Randomly choose question type
        question_type = random.choice(['note_to_mode', 'mode_to_note'])
        
        if question_type == 'note_to_mode':
            scale, note, correct_mode = get_random_note_to_mode_question()
            print(f"\nQuestion: In the {scale} major scale, what mode starts on {note}?")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            if answer.lower() == correct_mode.lower():
                print("✓ Correct!")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct_mode}")
        
        else:  # mode_to_note
            scale, mode, correct_note = get_random_mode_to_note_question()
            print(f"\nQuestion: In the {scale} major scale, what note does {mode} start on?")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            if answer.upper() == correct_note.upper():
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
