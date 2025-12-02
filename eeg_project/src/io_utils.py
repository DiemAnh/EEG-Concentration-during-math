import mne
import numpy as np

def load_edf(filepath):
    """Load EEG data from EDF file."""
    raw = mne.io.read_raw_edf(filepath, preload=True)
    return raw

def print_info(raw):
    """Print basic info about the EEG recording."""
    print("=== RAW INFO ===")
    print(raw.info)                    # full info dict
    print("Channels:", raw.ch_names)   # channel names
    print("Sampling frequency:", raw.info['sfreq'])
    print("Number of channels:", raw.info['nchan'])
    print("Subject info:", raw.info.get('subject_info'))
    print("Channel details:", raw.describe())
    print(raw.info['chs'])

file = load_edf('/Users/nguyenthidiemanh/PycharmProjects/Concentration during math/eeg_project/src/data/Subject00_1.edf')
file.plot(duration=6, start=100, color='red',highpass=0.5, lowpass = 10, picks=['EEG Fp1','EEG Fp2'])

