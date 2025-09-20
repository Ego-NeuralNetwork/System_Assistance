import sounddevice as sd
import soundfile as sf
import os

DATA_SET_PATH = "voice_dataset"

COMMANDS = ["open_chrome", "open_vscode", "clear_downloads", "show_cpu", "run_script"]
SAMPLES_PER_COMMAND = 15

DURATION = 3
FS = 16000

def record_command(command, index):
    filename = os.path.join(DATA_SET_PATH, command, f"sample{index}.wav")
    print(f"\n Say '{command.replace('_', ' ')}' (Recording {index}/{SAMPLES_PER_COMMAND})...")
    recording = sd.rec(int(FS * DURATION), dtype='float32', samplerate=FS, channels=1)
    sd.wait()
    sf.write(filename, recording, FS)
    print(f"✅ Saved {filename}")

def main():
    for command in COMMANDS:         
         print(f"\n=== Recording samples for: {command} ===")
         for i in range(1, SAMPLES_PER_COMMAND + 1):
             input("Press Enter when ready...")
             record_command(command, i)

if __name__ == "__main__":
    main()