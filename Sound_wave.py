
import wave
import math
import struct

sample_rate = 44100
duration = 6

# Pleasant musical notes
notes = [523.25, 659.25, 783.99, 659.25,
         523.25, 659.25, 783.99, 1046.50]

note_duration = duration / len(notes)

with wave.open("sound.wav", "w") as file:
    file.setnchannels(1)
    file.setsampwidth(2)
    file.setframerate(sample_rate)

    for frequency in notes:
        for i in range(int(sample_rate * note_duration)):
            t = i / sample_rate

            # Smooth start and end
            envelope = min(1, t * 12, (note_duration - t) * 12)
            sound = (
                math.sin(2 * math.pi * frequency * t) * 0.65
                + math.sin(2 * math.pi * frequency * 2 * t) * 0.15
            )

            value = int(11000 * envelope * sound)
            file.writeframesraw(struct.pack("<h", value))

print("Pleasant Alarm Sound Created!")
