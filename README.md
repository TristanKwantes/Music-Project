# Guitar Practice Tool

A comprehensive command-line application to practice guitar theory with randomized questions across 11 different exercises.

## Features

- **11 Different Exercises**: From basic scales to advanced chord progressions
- **Scale Practice**: Test your knowledge of major scales by identifying specific notes
- **Modes Practice**: Learn guitar modes with two-way questions (note-to-mode and mode-to-note)
- **Interval Recognition**: Master intervals between notes
- **Chord Construction**: Build and identify various chord types
- **Circle of Fifths**: Navigate key relationships and understand key signatures
- **Relative Keys**: Learn relative and parallel key relationships
- **Chord Progressions**: Master common progressions and harmonic functions
- **Fretboard Navigation**: Learn note locations across the fretboard
- **Scale Degrees**: Understand scale degree names and functions
- **Arpeggio Practice**: Build and identify arpeggios
- **Key Signatures**: Recognize and recall key signatures
- **Score Tracking**: Keep track of your accuracy as you practice
- **Randomized Questions**: Every session is different to keep you sharp

## Installation

No external dependencies required! Just Python 3.x.

## How to Use

### Running the Main Menu

Start the program with:

```bash
python guitar_practice.py
```

You'll see a menu with all available exercises:

```
============================================================
    GUITAR PRACTICE EXERCISES
============================================================

Choose an exercise:
 1. Scale Practice - Identify notes in major scales
 2. Modes Practice - Learn modes and their relationships
 3. Interval Recognition - Practice intervals between notes
 4. Chord Construction - Build and identify chords
 5. Circle of Fifths - Navigate key relationships
 6. Relative Keys - Learn relative and parallel keys
 7. Chord Progressions - Master common progressions
 8. Fretboard Navigation - Learn the fretboard
 9. Scale Degrees - Understand scale degree functions
10. Arpeggio Practice - Build and identify arpeggios
11. Key Signatures - Master key signature recognition
12. Exit
============================================================
```

## Exercise Descriptions

## Exercise Descriptions

### 1. Scale Practice

Select option **1** to practice major scales.

**Example questions:**
- "What is the second note of the F major scale?" 
  - Answer: `G`
- "What is the fifth note of the A major scale?"
  - Answer: `E`

**Covered scales:** All 12 major scales (C, D, E, F, G, A, B, Db, Eb, Gb, Ab, Bb)

### 2. Modes Practice

Select option **2** to practice guitar modes.

**Question types:**

1. **Note to Mode**: Given a scale and note, identify the mode
   - Example: "In the C major scale, what mode starts on D?"
   - Answer: `Dorian`

2. **Mode to Note**: Given a scale and mode, identify the starting note
   - Example: "In the G major scale, what note does Lydian start on?"
   - Answer: `C`

**The 7 Modes:** Ionian, Dorian, Phrygian, Lydian, Mixolydian, Aeolian, Locrian

### 3. Interval Recognition

Practice identifying intervals between notes.

**Question types:**
- "What interval is from C to E?" → `Major 3rd`
- "What note is a Perfect 5th above G?" → `D`

**Covered intervals:** Minor 2nd through Octave (all 12 intervals)

### 4. Chord Construction

Build chords from scratch or identify chord qualities.

**Example questions:**
- "What notes are in a Dm7 chord?" → `D F A C`
- "The notes E-G#-B form what chord?" → `E major`

**Chord types:** Major, Minor, Diminished, Augmented, Major 7th, Minor 7th, Dominant 7th, Half-Diminished, Diminished 7th

### 5. Circle of Fifths

Navigate the circle of fifths and understand key relationships.

**Question types:**
- "What key is 3 steps clockwise from C?" → `A`
- "How many sharps in E major?" → `4`
- "Which key has 2 flats?" → `Bb`

### 6. Relative Keys

Learn relative and parallel key relationships.

**Question types:**
- "What is the relative minor of F major?" → `Dm`
- "What is the parallel minor of G major?" → `Gm`

**Concepts:** Relative keys (same signature), Parallel keys (same root)

### 7. Chord Progressions

Master common chord progressions and harmonic functions.

**Question types:**
- "In C major, what progression is C-F-G?" → `I-IV-V`
- "What are the chords for ii-V-I in G major?" → `Am D G`
- "In D major, what is the function of the A chord?" → `V`

**Common progressions:** I-IV-V, I-V-vi-IV, ii-V-I, and more

### 8. Fretboard Navigation

Learn note locations across the guitar fretboard (standard tuning).

**Question types:**
- "What note is at fret 5 on the A string?" → `D`
- "What fret is the note G on the D string?" → `5`
- "Find an octave of C from the 3rd fret, 5th string" → Various positions

**Tuning:** E-A-D-G-B-E (standard)

### 9. Scale Degrees

Understand scale degree names and their harmonic functions.

**Question types:**
- "What scale degree is E in C major?" → `3`
- "What is the 5th degree of G major?" → `D` (Dominant)
- "What is the name of the 4th scale degree?" → `Subdominant`

**Degrees:** Tonic, Supertonic, Mediant, Subdominant, Dominant, Submediant, Leading Tone

### 10. Arpeggio Practice

Build and identify arpeggios (chord tones played individually).

**Question types:**
- "What notes are in a C major arpeggio?" → `C E G`
- "The notes A-C-E form what type of A arpeggio?" → `Minor`

**Arpeggio types:** Major, Minor, Diminished, Augmented, Major 7th, Minor 7th, Dominant 7th

### 11. Key Signatures

Master key signature recognition for major and minor keys.

**Question types:**
- "How many sharps are in A major?" → `3`
- "Which major key has 2 flats?" → `Bb`
- "What are the sharps in D major?" → `F# C#`

### Running Individual Exercises

You can also run each exercise directly:

```bash
python scale_practice.py
python modes_practice.py
python intervals_practice.py
python chords_practice.py
python circle_of_fifths_practice.py
python relative_keys_practice.py
python progressions_practice.py
python fretboard_practice.py
python scale_degrees_practice.py
python arpeggio_practice.py
python key_signatures_practice.py
```

## General Tips

**For all exercises:**
- Answers are generally case-insensitive
- Type `quit` or `exit` anytime to return to the main menu
- Your score is tracked and displayed in real-time

## Scoring

All exercises track your performance in real-time:
- Total questions answered
- Correct answers
- Accuracy percentage

Your final score is displayed when you exit each exercise.

## Tips for Practice

### Recommended Learning Path

1. **Beginners**: Start with Scale Practice → Fretboard Navigation → Interval Recognition
2. **Intermediate**: Modes Practice → Chord Construction → Scale Degrees
3. **Advanced**: Chord Progressions → Circle of Fifths → Key Signatures → Arpeggio Practice

### General Practice Tips

1. **Practice regularly**: 10-15 minutes daily is better than long irregular sessions
2. **Focus on weak areas**: Notice patterns in your mistakes
3. **Visualize the fretboard**: Try to picture where notes/chords are located
4. **Understand relationships**: Learn the theory behind the patterns
5. **Mix it up**: Rotate between exercises to keep practice engaging
6. **Set goals**: Aim for 90%+ accuracy before moving to harder exercises
7. **Apply to instrument**: Practice what you learn on your actual guitar

## Files

- `guitar_practice.py` - Main menu launcher
- `scale_practice.py` - Major scale practice
- `modes_practice.py` - Guitar modes practice
- `intervals_practice.py` - Interval recognition
- `chords_practice.py` - Chord construction
- `circle_of_fifths_practice.py` - Circle of fifths navigation
- `relative_keys_practice.py` - Relative and parallel keys
- `progressions_practice.py` - Chord progressions
- `fretboard_practice.py` - Fretboard navigation
- `scale_degrees_practice.py` - Scale degree functions
- `arpeggio_practice.py` - Arpeggio practice
- `key_signatures_practice.py` - Key signature recognition

## License

Free to use for your musical journey! 🎸
