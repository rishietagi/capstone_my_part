import os
import csv

# Paths to the audio directory and annotation file
audio_dir = r"Kannada_male_mono\Kannada_male_mono\Kannada_male_audio"
annotation_file = r"Kannada_male_mono\Kannada_male_mono\Kannada_male_mono.txt"
output_csv = "male.csv"

# Read the annotations file
annotations = {}
with open(annotation_file, 'r', encoding='utf-8') as file:
    for line in file:
        # Skip empty or malformed lines
        if line.strip() and '\t' in line:
            audio_file, text = line.strip().split('\t', 1)  # Split by tab
            annotations[audio_file.strip().lower()] = text.strip()

# Generate the CSV file
with open(output_csv, mode='w', newline='', encoding='utf-8') as csv_file:
    csv_writer = csv.writer(csv_file)
    csv_writer.writerow(["audio_path", "text"])  # Header row

    for audio_file in sorted(os.listdir(audio_dir)):
        normalized_file = audio_file.split('.')[0].strip().lower()  # Remove extension for matching
        if normalized_file in annotations:
            audio_path = os.path.join(audio_dir, audio_file)
            csv_writer.writerow([audio_path, annotations[normalized_file]])
        else:
            print(f"Warning: No annotation found for {audio_file}")

print(f"CSV file created: {output_csv}")
