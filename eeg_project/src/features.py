import numpy as np
from scipy.stats import kurtosis, skew
from scipy.signal import find_peaks

def extract_features(data, sfreq):
    """
    Extract time-domain features from EEG data.

    Parameters
    ----------
    data : np.ndarray
        EEG signal (channels x samples).
    sfreq : float
        Sampling frequency (Hz).

    Returns
    -------
    dict
        Dictionary with computed features.
    """
    features = {}

    # Peak-to-Peak amplitude
    features["ptp"] = np.ptp(data, axis=1)

    # Number of Peaks (loop per channel)
    num_peaks = []
    for ch in data:
        peaks, _ = find_peaks(ch)
        num_peaks.append(len(peaks))
    features["num_peaks"] = np.array(num_peaks)

    # Mean Absolute Value
    features["mean_abs"] = np.mean(np.abs(data), axis=1)

    # Mean, Std, Max, Min
    features["mean"] = np.mean(data, axis=1)
    features["std"] = np.std(data, axis=1)
    features["max"] = np.max(data, axis=1)
    features["min"] = np.min(data, axis=1)

    # Kurtosis, Skewness
    features["kurtosis"] = kurtosis(data, axis=1)
    features["skewness"] = skew(data, axis=1)

    # Zero Crossing Rate
    zero_crossings = ((data[:, :-1] * data[:, 1:]) < 0).sum(axis=1)
    features["zcr"] = zero_crossings / data.shape[1] * sfreq

    return features
