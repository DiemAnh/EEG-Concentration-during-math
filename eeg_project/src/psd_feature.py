from mne.time_frequency import psd_array_welch

def compute_psd(raw, fmin=1., fmax=40.):
    data = raw.get_data()
    sfreq = raw.info["sfreq"]
    psd, freqs = psd_array_welch(data, sfreq=sfreq, fmin=fmin, fmax=fmax)
    return psd, freqs

def extract_band_power(psd, freqs, bands=None):
    """Extract average power in specific frequency bands."""
    if bands is None:
        bands = {'delta': (1,4), 'theta': (4,8), 'alpha': (8,13), 'beta': (13,30)}
    band_powers = {}
    for band, (fmin, fmax) in bands.items():
        idx = (freqs >= fmin) & (freqs <= fmax)
        band_powers[band] = psd[:, idx].mean()
    return band_powers

