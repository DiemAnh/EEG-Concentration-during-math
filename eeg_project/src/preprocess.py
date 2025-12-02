from mne.filter import filter_data


def bandpass_filter(raw, l_freq=0.5, h_freq=45):
    """Apply bandpass filter."""
    raw_filtered = raw.copy().filter(l_freq=l_freq, h_freq=h_freq)
    return raw_filtered

def rereference(raw):
    """Re-reference EEG to average."""
    raw_reref = raw.copy().set_eeg_reference('average')
    return raw_reref
