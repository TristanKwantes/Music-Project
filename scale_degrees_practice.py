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
    'Ab': ['Ab', 'Bb', 'C', 'Db', 'Eb', 'F', 'G'],
}

# Scale degree functions
DEGREE_FUNCTIONS = {
    1: {'name': 'Tonic', 'function': 'Home/Rest'},
    2: {'name': 'Supertonic', 'function': 'Tension/Motion to dominant'},
    3: {'name': 'Mediant', 'function': 'Stability/Modal character'},
    4: {'name': 'Subdominant', 'function': 'Pre-dominant/Tension'},
    5: {'name': 'Dominant', 'function': 'Strong pull to tonic'},
    6: {'name': 'Submediant', 'function': 'Relative minor/Deceptive'},
    7: {'name': 'Leading Tone', 'function': 'Strong pull up to tonic'},
}

# Enharmonic equivalents
ENHARMONIC = {
    'Db': 'C#', 'Eb': 'D#', 'Gb': 'F#', 'Ab': 'G#', 'Bb': 'A#',
    'C#': 'C#', 'D#': 'D#', 'F#': 'F#', 'G#': 'G#', 'A#': 'A#'
}

def normalize_note(note):
    """Convert flats to sharps for comparison."""
    return ENHARMONIC.get(note, note)

def get_random_identify_degree_question():
    """Generate a question: what degree is this note in this scale?"""
    key = random.choice(list(SCALES.keys()))
    degree = random.randint(1, 7)
    note = SCALES[key][degree - 1]
    
    return key, note, degree

def get_random_find_note_question():
    """Generate a question: what note is the Xth degree in this scale?"""
    key = random.choice(list(SCALES.keys()))
    degree = random.randint(1, 7)
    correct_note = SCALES[key][degree - 1]
    
    return key, degree, correct_note

def get_random_function_question():
    """Generate a question: what is the function of this degree?"""
    degree = random.randint(1, 7)
    correct_name = DEGREE_FUNCTIONS[degree]['name']
    
    return degree, correct_name, DEGREE_FUNCTIONS[degree]['function']

def get_ordinal(n):
    """Convert number to ordinal (1 -> '1st', 2 -> '2nd', etc.)."""
    if n == 1:
        return '1st'
    elif n == 2:
        return '2nd'
    elif n == 3:
        return '3rd'
    else:
        return f'{n}th'

def main():
    print("=" * 50)
    print("    SCALE DEGREES PRACTICE")
    print("=" * 50)
    print("\nLearn scale degrees and their functions!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    score = 0
    total = 0
    
    while True:
        question_type = random.choice(['identify_degree', 'find_note', 'function'])
        
        if question_type == 'identify_degree':
            key, note, correct_degree = get_random_identify_degree_question()
            
            print(f"\nQuestion: What scale degree is {note} in {key} major?")
            print("(Enter a number 1-7)")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            try:
                degree_answer = int(answer)
                if degree_answer == correct_degree:
                    print("✓ Correct!")
                    print(f"   {note} is the {get_ordinal(correct_degree)} degree ({DEGREE_FUNCTIONS[correct_degree]['name']})")
                    score += 1
                else:
                    print(f"✗ Incorrect. The correct answer is: {correct_degree}")
                    print(f"   {note} is the {get_ordinal(correct_degree)} degree ({DEGREE_FUNCTIONS[correct_degree]['name']})")
            except ValueError:
                print(f"✗ Invalid input. The correct answer is: {correct_degree}")
        
        elif question_type == 'find_note':
            key, degree, correct_note = get_random_find_note_question()
            ordinal = get_ordinal(degree)
            
            print(f"\nQuestion: What is the {ordinal} degree of {key} major?")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            if normalize_note(answer.upper()) == normalize_note(correct_note):
                print("✓ Correct!")
                print(f"   {correct_note} is the {DEGREE_FUNCTIONS[degree]['name']}")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct_note}")
                print(f"   {correct_note} is the {DEGREE_FUNCTIONS[degree]['name']}")
        
        else:  # function
            degree, correct_name, function = get_random_function_question()
            ordinal = get_ordinal(degree)
            
            print(f"\nQuestion: What is the name of the {ordinal} scale degree?")
            print("(e.g., 'Tonic', 'Dominant', 'Subdominant')")
            answer = input("Your answer: ").strip()
            
            if answer.lower() in ['quit', 'exit']:
                break
            
            total += 1
            
            if answer.lower() == correct_name.lower():
                print("✓ Correct!")
                print(f"   Function: {function}")
                score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {correct_name}")
                print(f"   Function: {function}")
        
        print(f"Score: {score}/{total} ({(score/total*100):.1f}%)")
    
    print("\n" + "=" * 50)
    print(f"Final Score: {score}/{total}")
    if total > 0:
        print(f"Accuracy: {(score/total*100):.1f}%")
    print("Thanks for practicing!")
    print("=" * 50)

if __name__ == "__main__":
    main()
