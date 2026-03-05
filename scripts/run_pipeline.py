import os
import subprocess
import whisper


DATASET_PATH = "../dataset"


def transcribe_audio(audio_path):
    print(f"Transcribing {audio_path}...")
    model = whisper.load_model("base")
    result = model.transcribe(audio_path)

    transcript = result["text"]

    filename = os.path.basename(audio_path)
    name_without_ext = os.path.splitext(filename)[0]
    output_path = os.path.join(DATASET_PATH, f"{name_without_ext}.txt")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(transcript)

    print(f"Transcript saved: {output_path}")


def process_transcripts():
    for file in os.listdir(DATASET_PATH):

        full_path = os.path.join(DATASET_PATH, file)

        # STEP 1: If audio file → transcribe first
        if file.endswith(".mp3") or file.endswith(".wav"):
            transcribe_audio(full_path)

        # STEP 2: If demo transcript → create v1
        if file.startswith("demo_") and file.endswith(".txt"):
            subprocess.run(["python", "extractor.py", full_path])
            account_id = file.replace("demo_", "").replace(".txt", "")
            subprocess.run(["python", "agent_generator.py", account_id, "v1"])

        # STEP 3: If onboarding transcript → create v2
        if file.startswith("onboarding_") and file.endswith(".txt"):
            subprocess.run(["python", "update_from_onboarding.py", full_path])
            account_id = file.replace("onboarding_", "").replace(".txt", "")
            subprocess.run(["python", "agent_generator.py", account_id, "v2"])


if __name__ == "__main__":
    print("Starting full pipeline...")
    process_transcripts()
    print("Pipeline completed successfully.")