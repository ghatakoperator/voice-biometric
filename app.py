from flask import Flask, request, jsonify
import os
from scripts import preprocess, separate_voices, extract_feautures
from pyannote.audio import Pipeline, Model, Inference
import logging
import tempfile
import shutil
import os

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
app = Flask(__name__)
TEMP_DIR = tempfile.gettempdir()
@app.route('/diarize', methods=['POST'])
def diarize_audio():
    try:
        input_file = request.files['input_file']
    except KeyError as e:
        return jsonify({"error": f"Missing file in request: {e}"}), 400

    if not input_file:
        return jsonify({"error": "input_file is required"}), 400

    input_path = os.path.abspath(os.path.join('data/input', 'input.wav'))
    input_file.save(input_path)

    # separated_output_dir = os.path.abspath("data/processed/separated_voices")
    temp_output_dir = os.path.join(TEMP_DIR, "separated_voices")
    # Clear the temporary directory
    if os.path.exists(temp_output_dir):
        shutil.rmtree(temp_output_dir)
    os.makedirs(temp_output_dir, exist_ok=True)
    num_speakers = 10

    # Separate Voices
    pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization", use_auth_token= os.getenv("HF_TOKEN"))

    speakers = separate_voices.perform_diarization(input_path, temp_output_dir, pipeline, num_speakers)

    return jsonify({
        "message": "Audio diarization completed successfully!",
        "speakers": list(speakers)
    })

@app.route('/verify', methods=['POST'])
def verify_audio():
    try:
        reference_file = request.files['reference_file']
    except KeyError as e:
        return jsonify({"error": f"Missing file in request: {e}"}), 400

    if not reference_file:
        return jsonify({"error": "reference_file is required"}), 400

    reference_path = os.path.abspath(os.path.join('data/input', 'reference.wav'))
    reference_file.save(reference_path)

    # separated_output_dir = os.path.abspath("data/processed/separated_voices")
    temp_output_dir = os.path.join(TEMP_DIR, "separated_voices")
    threshold = 0.6

    # Verify Speakers
    model = Model.from_pretrained("pyannote/embedding", use_auth_token=os.getenv("HF_TOKEN"))
    inference = Inference(model, window="whole")
    verification_results = separate_voices.verify_speakers(reference_path, temp_output_dir, threshold, inference)
    if os.path.exists(temp_output_dir):
        shutil.rmtree(temp_output_dir)
    # Find the speaker with the highest percentage
    # best_match = max(verification_results, key=lambda x: x['percentage'])
    # return jsonify({
    #     "message": "Speaker verification completed successfully!",
    #     "best_match": best_match
    # })
    return jsonify({
        "message": "Speaker verification completed successfully!",
        "verification_results": verification_results
    })

@app.route('/features', methods=['GET'])
def extract_features_endpoint():
    separated_output_dir = os.path.abspath("data/processed/separated_voices")
    for filename in os.listdir(separated_output_dir):
        if filename.endswith(".wav"):
            speaker_file = os.path.join(separated_output_dir, filename)
            base_filename = os.path.splitext(filename)[0]
            extract_feautures.extract_mfcc(speaker_file, os.path.abspath(f"data/features/mfcc_{base_filename}.png"))
            extract_feautures.compute_spectrogram(speaker_file, os.path.abspath(f"data/features/spectrogram_{base_filename}.png"))
            extract_feautures.compute_chroma(speaker_file, os.path.abspath(f"data/features/chroma_{base_filename}.png"))

    return jsonify({"message": "Features extracted successfully!"})

if __name__ == '__main__':
    app.run(debug=True)

