# import librosa
# import noisereduce as nr
# import soundfile as sf

# def normalize_audio(input_file, output_file):
#     y, sr = librosa.load(input_file, sr=None)
#     y_normalized = librosa.util.normalize(y)
#     sf.write(output_file, y_normalized, sr)

# def remove_background_noise(input_file, output_file):
#     y, sr = librosa.load(input_file, sr=None)
#     reduced_noise = nr.reduce_noise(y, sr=sr)
#     sf.write(output_file, reduced_noise, sr)
# # def remove_background_noise(input_file, output_file):
# #     y, sr = librosa.load(input_file, sr=None)
    
# #     # Adjust noise reduction parameters
# #     reduced_noise = nr.reduce_noise(
# #         y=y,
# #         sr=sr,
# #         prop_decrease=0.98,  # Proportion of noise to decrease
# #         time_mask_smooth_ms=80,  # Time mask smoothing in milliseconds
# #         n_fft=2048,  # Number of FFT components
# #         win_length=None,  # Window length (use default)
# #         hop_length=512,  # Number of samples between successive frames
       
# #     )
    
# #     sf.write(output_file, reduced_noise, sr)
# # def process_audio(input_file, normalized_output_file, cleaned_output_file):
# #     normalize_audio(input_file, normalized_output_file)
# #     intermediate_file = normalized_output_file.replace(".wav", "_intermediate.wav")
# #     remove_background_noise(normalized_output_file, intermediate_file)
# #     remove_background_noise(intermediate_file, cleaned_output_file)

# if __name__ == "__main__":
#     input_file = "data/input/sample3.wav"
#     normalized_output_file = "data/processed/normalized.wav"
#     cleaned_output_file = "data/processed/clean.wav"

#     normalize_audio(input_file, normalized_output_file)
#     remove_background_noise(normalized_output_file, cleaned_output_file)
