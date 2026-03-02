import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

def extract_mfcc(input_file, output_file, num_mfcc=13):
    y, sr = librosa.load(input_file, sr=None)
    mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=num_mfcc)
    plt.figure(figsize=(10, 4))
    librosa.display.specshow(mfccs, sr=sr, x_axis='time')
    plt.colorbar()
    plt.title('MFCC')
    plt.tight_layout()
    plt.savefig(output_file)

def compute_spectrogram(input_file, output_file):
    y, sr = librosa.load(input_file, sr=None)
    spectrogram = librosa.feature.melspectrogram(y=y, sr=sr)
    plt.figure(figsize=(10, 4))
    librosa.display.specshow(librosa.power_to_db(spectrogram, ref=np.max), sr=sr, x_axis='time', y_axis='mel')
    plt.colorbar(format='%+2.0f dB')
    plt.title('Mel Spectrogram')
    plt.tight_layout()
    plt.savefig(output_file)

def compute_chroma(input_file, output_file):
    y, sr = librosa.load(input_file, sr=None)
    chroma = librosa.feature.chroma_stft(y=y, sr=sr)
    plt.figure(figsize=(10, 4))
    librosa.display.specshow(chroma, sr=sr, x_axis='time', y_axis='chroma')
    plt.colorbar()
    plt.title('Chroma Features')
    plt.tight_layout()
    plt.savefig(output_file)

if __name__ == "__main__":
    cleaned_audio = "data/processed/clean.wav"
    extract_mfcc(cleaned_audio, "data/features/mfcc.png")
    compute_spectrogram(cleaned_audio, "data/features/spectrogram.png")
    compute_chroma(cleaned_audio, "data/features/chroma.png")
