# consider a sound  , Write a program to transform the sound in such a way that when played it sounds in (i) 2x speed (ii) 1/2 x speed (iii) Nx speed , where N is provided by user


import soundfile as sf
import sounddevice as sd
import matplotlib.pyplot as plt

# Read input sound
signal, fs = sf.read("input12.wav")   # place input.wav in same folder

print("Original Sampling Frequency:", fs)

print("\nChoose speed:")
print("1. 2x speed")
print("2. 0.5x speed")
print("3. Nx speed")

choice = int(input("Enter choice: "))

if choice == 1:
    new_fs = int(2 * fs)

elif choice == 2:
    new_fs = int(0.5 * fs)

elif choice == 3:
    N = float(input("Enter N: "))
    new_fs = int(N * fs)

else:
    print("Invalid choice")
    exit()

print("New sampling frequency",new_fs)
print("Playing sound...")
sd.play(signal, new_fs)
sd.wait()

# Plot sampling frequency before and after
labels = ["Original fs", "New fs"]
values = [fs, new_fs]

plt.figure()
plt.bar(labels, values)
plt.ylabel("Sampling Frequency (Hz)")
plt.title("Sampling Frequency Before and After Speed Change")
plt.show()
    