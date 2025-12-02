from mne.preprocessing import ICA



def run_ica(raw, n_components=15, method='fastica'):
    """Run ICA decomposition."""
    ica = ICA(n_components=n_components, random_state=97, method=method)
    ica.fit(raw)
    return ica

def apply_ica(raw, ica, exclude=None):
    if exclude is None:
        exclude = ica.exclude
    return ica.apply(raw.copy(), exclude=exclude)



