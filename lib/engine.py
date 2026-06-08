"""Novel MIDI generation engine for the SuperInstance fleet."""
import json, random, math

def generate(ternary_vector, base_pitch=60, mode='standard'):
    notes = [base_pitch]
    for i, v in enumerate(ternary_vector):
        if mode == 'chaos':
            # Logistic map-inspired: next = r * last * (1-last)
            r = 3.57 + (v * 0.43)  # chaotic regime
            pitch = notes[-1] + int(r * (notes[-1]/127) * (1 - notes[-1]/127) * 24)
        elif mode == 'fractal':
            # Recursive subdivision: each step subdivides the interval
            depth = abs(v) + 1
            step = 12 / (2 ** depth)
            pitch = notes[-1] + int(step * (1 if v >= 0 else -1))
        else:
            pitch = notes[-1] + (4 if v == 1 else -4 if v == -1 else 0)
        notes.append(max(0, min(127, pitch)))
    return notes

if __name__ == '__main__':
    v = [1,0,-1,1,0,-1,1,1]
    for mode in ['standard', 'chaos', 'fractal']:
        notes = generate(v, 60, mode)
        print(f"{mode}: {notes[:5]}... len={len(notes)}")
