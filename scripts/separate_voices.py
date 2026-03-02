# import os
# from pyAudioAnalysis import audioSegmentation as aS

# def separate_voices(input_file, output_dir, n_speakers=2):
#     if not os.path.exists(output_dir):
#         os.makedirs(output_dir)
    
#     # Perform speaker diarization
#     result = aS.speaker_diarization(input_file, n_speakers=n_speakers, plot_res=False)
    
#     if len(result) >= 2:
#         segments, classes = result[:2]  # Take the first two elements if more are returned
#     else:
#         print("Unexpected result format from speaker_diarization")
#         return
    
#     # Check if segments and classes are integers
#     if isinstance(segments, int) and isinstance(classes, int):
#         # Handle case where they are counts, not iterable objects
#         print(f"Speaker diarization returned {segments} segments and {classes} classes.")
#         return
    
#     # Continue with your logic to save segments
#     for i, (segment, cls) in enumerate(zip(segments, classes)):
#         start, end = segment
#         output_file = os.path.join(output_dir, f"speaker_{cls}_segment_{i}.wav")
        
#         # Extract the segment and save to file
#         command = f"ffmpeg -i {input_file} -ss {start} -to {end} -c copy {output_file}"
#         os.system(command)

# if __name__ == "__main__":
#     # Example usage
#     input_file = "path/to/cleaned_audio.wav"
#     output_dir = "path/to/output_directory"
#     n_speakers = 4
    
#     separate_voices(input_file, output_dir, n_speakers)
# from pyannote.core import Segment
# from pyannote.audio import Pipeline
# import os
# from pydub import AudioSegment
# from collections import defaultdict
# # import torch
# # from torch import threshold

# # def separate_voices(input_file, output_dir, pipeline):
# #     # Perform speaker diarization
# #     diarization = pipeline(input_file)
    
# #     # Ensure output directory exists
# #     os.makedirs(output_dir, exist_ok=True)
    
# #     # Load the audio file
# #     audio = AudioSegment.from_wav(input_file)
    
# #     # Iterate over the segments and save separated audio files
# #     for i, segment in enumerate(diarization.itersegments()):
# #         start_time = segment.start * 1000  
# #         end_time = segment.end * 1000      
# #         speaker_audio = audio[start_time:end_time]
        
# #         speaker_output_file = os.path.join(output_dir, f"speaker_segment_{i}.wav")
# #         speaker_audio.export(speaker_output_file, format="wav")

# # def separate_voices(input_file, output_dir, pipeline):
# #     print("Starting speaker diarization...")
# #     # Perform speaker diarization
# #     diarization = pipeline(input_file)
# #     print("Speaker diarization completed.")
    
# #     # Ensure output directory exists
# #     os.makedirs(output_dir, exist_ok=True)
# #     print(f"Output directory '{output_dir}' is ready.")
    
# #     # Load the audio file
# #     audio = AudioSegment.from_wav(input_file)
# #     print(f"Loaded audio file '{input_file}'.")
    
# #     # Dictionary to store audio segments for each speaker
# #     speaker_segments = defaultdict(list)
    
# #     # Iterate over the segments and collect them for each speaker
# #     for turn, _, speaker in diarization.itertracks(yield_label=True):
# #         start_time = turn.start * 1000  
# #         end_time = turn.end * 1000
# #         speaker_segments[speaker].append(audio[start_time:end_time])
# #         print(f"Segment for speaker {speaker} from {start_time}ms to {end_time}ms added.")
    
# #     # Concatenate segments for each speaker and save them
# #     for speaker, segments in speaker_segments.items():
# #         concatenated_audio = segments[0]
# #         for segment in segments[1:]:
# #             concatenated_audio += segment
        
# #         speaker_output_file = os.path.join(output_dir, f"speaker_{speaker}.wav")
# #         concatenated_audio.export(speaker_output_file, format="wav")
# #         print(f"Saved concatenated audio for speaker {speaker} to '{speaker_output_file}'.")

# # if __name__ == "__main__":
# #     # Load pre-trained pipeline with authentication token
# #     pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization", )

# #     cleaned_audio = "data/processed/clean.wav"
# #     separated_output_dir = "data/processed/separated/"
# #     separate_voices(cleaned_audio, separated_output_dir, pipeline)
# #     print("Voice separation completed.")

# # def refine_segments(diarization, threshold=0.5):
# #     """
# #     Refine the diarization segments by merging short segments and filtering out uncertain segments.
# #     """
# #     refined_diarization = []
# #     current_speaker = None
# #     current_segment = None

# #     for turn, _, speaker in diarization.itertracks(yield_label=True):
# #         if current_speaker is None:
# #             current_speaker = speaker
# #             current_segment = Segment(start=turn.start, end=turn.end)
# #         elif speaker == current_speaker:
# #             current_segment = Segment(start=current_segment.start, end=turn.end)
# #         else:
# #             if current_segment.end - current_segment.start >= threshold:
# #                 refined_diarization.append((current_segment, current_speaker))
# #             current_speaker = speaker
# #             current_segment = Segment(start=turn.start, end=turn.end)

# #     if current_segment.end - current_segment.start >= threshold:
# #         refined_diarization.append((current_segment, current_speaker))

# #     return refined_diarization


# def separate_voices(input_file, output_dir, pipeline, num_speakers=None):
#     print("Starting speaker diarization...")
    
#     # Configure the diarization pipeline to use the specified number of speakers if provided
#     if num_speakers:
#         diarization = pipeline(input_file, num_speakers=num_speakers)
#     else:
#         diarization = pipeline(input_file)
    
#     print("Speaker diarization completed.")
#     # refined_diarization = refine_segments(diarization)
    
#     # Ensure output directory exists
#     os.makedirs(output_dir, exist_ok=True)
#     print(f"Output directory '{output_dir}' is ready.")
    
#     # Load the audio file
#     audio = AudioSegment.from_wav(input_file)
#     print(f"Loaded audio file '{input_file}'.")
    
#     # Dictionary to store audio segments for each speaker
#     speaker_segments = defaultdict(list)
    
#     # Iterate over the segments and collect them for each speaker
#     for turn, _, speaker in diarization.itertracks(yield_label=True):
#         start_time = turn.start * 1000  
#         end_time = turn.end * 1000
#         speaker_segments[speaker].append(audio[start_time:end_time])
#         print(f"Segment for speaker {speaker} from {start_time}ms to {end_time}ms added.")
    
#     # Concatenate segments for each speaker and save them
#     for speaker, segments in speaker_segments.items():
#         concatenated_audio = segments[0]
#         for segment in segments[1:]:
#             concatenated_audio += segment
        
#         speaker_output_file = os.path.join(output_dir, f"speaker_{speaker}.wav")
#         concatenated_audio.export(speaker_output_file, format="wav")
#         print(f"Saved concatenated audio for speaker {speaker} to '{speaker_output_file}'.")
#     # for segment, speaker in refined_diarization:
#     #     start_time = segment.start * 1000  
#     #     end_time = segment.end * 1000
#     #     speaker_segments[speaker].append(audio[start_time:end_time])
#     #     print(f"Segment for speaker {speaker} from {start_time}ms to {end_time}ms added.")
    
#     # for speaker, segments in speaker_segments.items():
#     #     concatenated_audio = segments[0]
#     #     for segment in segments[1:]:
#     #         concatenated_audio += segment
        
#     #     speaker_output_file = os.path.join(output_dir, f"speaker_{speaker}.wav")
#     #     concatenated_audio.export(speaker_output_file, format="wav")
#     #     print(f"Saved concatenated audio for speaker {speaker} to '{speaker_output_file}'.")


# if __name__ == "__main__":
#     # Load pre-trained pipeline with authentication token
#     pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization", )

#     cleaned_audio = "data/processed/clean.wav"
#     separated_output_dir = "data/processed/separated/"
    
#     # Set the number of speakers to 4
#     num_speakers = 10
    
#     separate_voices(cleaned_audio, separated_output_dir, pipeline, num_speakers=num_speakers)
#     print("Voice separation completed.")
# scripts/separate_voices.py
# scripts/separate_voices.py
from pyannote.audio import Pipeline, Model, Inference
from pyannote.core import Segment
import os
from pydub import AudioSegment
from collections import defaultdict
import numpy as np
import librosa
from scipy.spatial.distance import cdist
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
def extract_pyannote_embedding(audio_file, inference):
    embedding = inference(audio_file)
    # Ensure the embedding is 2-dimensional
    if len(embedding.shape) == 1:
        embedding = embedding.reshape(1, -1)
    return embedding

def extract_mfcc_embedding(audio_file):
    y, sr = librosa.load(audio_file, sr=None)
    mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    mfccs = np.mean(mfccs, axis=1)
    # Ensure the embedding is 2-dimensional
    if len(mfccs.shape) == 1:
        mfccs = mfccs.reshape(1, -1)
    return mfccs

def cosine_similarity(embedding1, embedding2):
    distance = cdist(embedding1, embedding2, metric="cosine")[0, 0]
    similarity = 1 - distance
    return similarity

# def separate_voices(input_file, output_dir, pipeline, threshold, num_speakers=None, inference=None, min_cluster_size= None):
#     print("Starting speaker diarization...")

#     # Perform diarization
#     if num_speakers:
#         diarization = pipeline({'uri': 'input', 'audio': input_file}, num_speakers=num_speakers)
#     else:
#         diarization = pipeline({'uri': 'input', 'audio': input_file})

#     print("Speaker diarization completed.")

#     # Ensure output directory exists
#     os.makedirs(output_dir, exist_ok=True)
#     print(f"Output directory '{output_dir}' is ready.")

#     # Load the audio file
#     audio = AudioSegment.from_wav(input_file)
#     print(f"Loaded audio file '{input_file}'.")

#     # Dictionary to store audio segments for each speaker
#     speaker_segments = defaultdict(list)

#     # Iterate over the segments and collect them for each speaker
#     for turn, _, speaker in diarization.itertracks(yield_label=True):
#         start_time = turn.start * 1000  # Convert to milliseconds
#         end_time = turn.end * 1000
#         speaker_segments[speaker].append(audio[start_time:end_time])
#         print(f"Segment for speaker {speaker} from {start_time}ms to {end_time}ms added.")

#     # Extract embeddings for the reference audio (basic.wav)
#     reference_audio_file = "data/input/basic.wav"
#     reference_pyannote_embedding = extract_pyannote_embedding(reference_audio_file, inference)
#     reference_mfcc_embedding = extract_mfcc_embedding(reference_audio_file)
#     reference_combined_embedding = np.concatenate((reference_pyannote_embedding, reference_mfcc_embedding), axis=1)
#     print(f"Extracted embeddings for reference audio '{reference_audio_file}'.")

#     # Concatenate segments for each speaker, save them, and compute similarity
#     for speaker, segments in speaker_segments.items():
#         concatenated_audio = segments[0]
#         for segment in segments[1:]:
#             concatenated_audio += segment

#         speaker_output_file = os.path.join(output_dir, f"speaker_{speaker}.wav")
#         concatenated_audio.export(speaker_output_file, format="wav")
#         print(f"Saved concatenated audio for speaker {speaker} to '{speaker_output_file}'.")

#         # Extract embeddings for the concatenated audio
#         speaker_pyannote_embedding = extract_pyannote_embedding(speaker_output_file, inference)
#         speaker_mfcc_embedding = extract_mfcc_embedding(speaker_output_file)
#         speaker_combined_embedding = np.concatenate((speaker_pyannote_embedding, speaker_mfcc_embedding), axis=1)

#         # Calculate similarity with the reference audio
#         similarity = cosine_similarity(reference_combined_embedding, speaker_combined_embedding)
#         print(f"Similarity of speaker {speaker} with reference audio: {similarity}")

#            # Determine if the speaker matches the reference speaker based on the threshold
#         if similarity >= threshold:
#             print(f"Speaker {speaker} matches the reference speaker (similarity: {similarity * 100:.2f}%).")
#         else:
#             print(f"Speaker {speaker} does not match the reference speaker (similarity: {similarity * 100:.2f}%).")

# def separate_voices(input_file, output_dir, reference_file, pipeline, threshold, num_speakers=None, inference=None, min_cluster_size=None):
#     logger.info("Starting speaker diarization...")
#
#     if num_speakers:
#         diarization = pipeline({'uri': 'input', 'audio': input_file}, num_speakers=num_speakers)
#     else:
#         diarization = pipeline({'uri': 'input', 'audio': input_file})
#
#     logger.info("Speaker diarization completed.")
#     os.makedirs(output_dir, exist_ok=True)
#     logger.info(f"Output directory '{output_dir}' is ready.")
#     audio = AudioSegment.from_wav(input_file)
#     logger.info(f"Loaded audio file '{input_file}'.")
#     speaker_segments = defaultdict(list)
#
#     for turn, _, speaker in diarization.itertracks(yield_label=True):
#         start_time = turn.start * 1000
#         end_time = turn.end * 1000
#         speaker_segments[speaker].append(audio[start_time:end_time])
#         # logger.info(f"Segment for speaker {speaker} from {start_time}ms to {end_time}ms added.")
#
#     reference_pyannote_embedding = extract_pyannote_embedding(reference_file, inference)
#     reference_mfcc_embedding = extract_mfcc_embedding(reference_file)
#     reference_combined_embedding = np.concatenate((reference_pyannote_embedding, reference_mfcc_embedding), axis=1)
#     logger.info(f"Extracted embeddings for reference audio '{reference_file}'.")
#
#     results = []
#
#     for speaker, segments in speaker_segments.items():
#         concatenated_audio = segments[0]
#         for segment in segments[1:]:
#             concatenated_audio += segment
#
#         speaker_output_file = os.path.join(output_dir, f"speaker_{speaker}.wav")
#         concatenated_audio.export(speaker_output_file, format="wav")
#         logger.info(f"Saved concatenated audio for speaker {speaker} to '{speaker_output_file}'.")
#         if os.path.exists(speaker_output_file):
#             logger.info(f"File '{speaker_output_file}' exists.")
#         else:
#             logger.error(f"File '{speaker_output_file}' was not created.")
#
#         speaker_pyannote_embedding = extract_pyannote_embedding(speaker_output_file, inference)
#         speaker_mfcc_embedding = extract_mfcc_embedding(speaker_output_file)
#         speaker_combined_embedding = np.concatenate((speaker_pyannote_embedding, speaker_mfcc_embedding), axis=1)
#
#         similarity = cosine_similarity(reference_combined_embedding, speaker_combined_embedding)
#         logger.info(f"Similarity of speaker {speaker} with reference audio: {similarity}")
#
#         match_status = "matches" if similarity >= threshold else "does not match"
#         result = {
#             "speaker": speaker,
#             "similarity": similarity,
#             "match_status": match_status
#         }
#         results.append(result)
#
#     return results
def perform_diarization(input_file, output_dir, pipeline, num_speakers=None):
    logger.info("Starting speaker diarization...")

    if num_speakers:
        diarization = pipeline({'uri': 'input', 'audio': input_file}, num_speakers=num_speakers)
    else:
        diarization = pipeline({'uri': 'input', 'audio': input_file})

    logger.info("Speaker diarization completed.")
    os.makedirs(output_dir, exist_ok=True)
    logger.info(f"Output directory '{output_dir}' is ready.")
    audio = AudioSegment.from_wav(input_file)
    logger.info(f"Loaded audio file '{input_file}'.")
    speaker_segments = defaultdict(list)

    for turn, _, speaker in diarization.itertracks(yield_label=True):
        start_time = turn.start * 1000
        end_time = turn.end * 1000
        speaker_segments[speaker].append(audio[start_time:end_time])
        # logger.info(f"Segment for speaker {speaker} from {start_time}ms to {end_time}ms added.")

    for speaker, segments in speaker_segments.items():
        concatenated_audio = segments[0]
        for segment in segments[1:]:
            concatenated_audio += segment

        speaker_output_file = os.path.join(output_dir, f"speaker_{speaker}.wav")
        concatenated_audio.export(speaker_output_file, format="wav")
        logger.info(f"Saved concatenated audio for speaker {speaker} to '{speaker_output_file}'.")

    return speaker_segments.keys()  # Return the speakers' identifiers

def verify_speakers(reference_file, output_dir, threshold, inference):
    logger.info("Starting speaker verification...")

    reference_pyannote_embedding = extract_pyannote_embedding(reference_file, inference)
    reference_mfcc_embedding = extract_mfcc_embedding(reference_file)
    reference_combined_embedding = np.concatenate((reference_pyannote_embedding, reference_mfcc_embedding), axis=1)
    logger.info(f"Extracted embeddings for reference audio '{reference_file}'.")

    results = []

    for filename in os.listdir(output_dir):
        if filename.endswith(".wav"):
            speaker_file = os.path.join(output_dir, filename)
            speaker_pyannote_embedding = extract_pyannote_embedding(speaker_file, inference)
            speaker_mfcc_embedding = extract_mfcc_embedding(speaker_file)
            speaker_combined_embedding = np.concatenate((speaker_pyannote_embedding, speaker_mfcc_embedding), axis=1)

            # Ensure the embedding is a 2D array
            speaker_combined_embedding = speaker_combined_embedding.reshape(1, -1)

            # similarity = cosine_similarity([reference_combined_embedding], [speaker_combined_embedding])[0][0]
            # logger.info(f"Similarity of file '{filename}' with reference audio: {similarity}")
            similarity = cosine_similarity(reference_combined_embedding, speaker_combined_embedding)
            logger.info(f"Similarity of file '{filename}' with reference audio: {similarity}")
            # Extract speaker identifier (e.g., SPEAKER_01)
            speaker_identifier = filename.replace("speaker_", "").replace(".wav", "")
            match_status = "matches" if similarity >= threshold else "does not match"
            result = {
                "speaker_file": speaker_identifier,
                "similarity": similarity,
                "match_status": match_status,
                'percentage': similarity * 100
            }
            results.append(result)

    return results



# import os
# import torch
# from asteroid.models import ConvTasNet
# from pydub import AudioSegment
# from huggingface_hub import login

# def load_audio(file_path):
#     audio = AudioSegment.from_wav(file_path)
#     samples = audio.get_array_of_samples()
#     waveform = torch.tensor(samples, dtype=torch.float32).unsqueeze(0) / 32768.0
#     return waveform, audio.frame_rate

# def save_audio(waveform, sample_rate, file_path):
#     waveform = waveform.squeeze().numpy() * 32768.0
#     audio = AudioSegment(
#         waveform.tobytes(),
#         frame_rate=sample_rate,
#         sample_width=2,  # Assuming 16-bit PCM
#         channels=1
#     )
#     audio.export(file_path, format="wav")

# def separate_voices(input_file, output_dir, num_speakers, device=torch.device("cpu")):
#     os.makedirs(output_dir, exist_ok=True)

#     print("Loading the audio file...")
#     waveform, sample_rate = load_audio(input_file)

#     print("Loading the Conv-TasNet model...")
#     model = ConvTasNet.from_pretrained("mpariente/ConvTasNet_WHAM_sepclean", use_auth_token=os.getenv("HF_AUTH_TOKEN")).to(device)
#     model.eval()

#     print("Separating the audio...")
#     waveform = waveform.to(device)
#     with torch.no_grad():
#         separated_waveforms = model(waveform)
    
#     for i, separated_waveform in enumerate(separated_waveforms[:num_speakers]):
#         output_file = os.path.join(output_dir, f"speaker_{i}.wav")
#         save_audio(separated_waveform.cpu(), sample_rate, output_file)
#         print(f"Saved separated audio for speaker {i} to '{output_file}'.")

#     # Clear memory
#     del model, separated_waveforms, waveform
#     torch.cuda.empty_cache()

