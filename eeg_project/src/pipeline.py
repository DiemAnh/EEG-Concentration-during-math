import os
from . import io_utils, preprocess, ica_utils, psd_feature, viz, features
from .io_utils import print_info


def run_pipeline(filepath, outdir='results'):
    os.makedirs(outdir, exist_ok=True)

    # Load
    raw = io_utils.load_edf(filepath)
    raw_info = print_info(raw)
    print(raw_info)
    # chuẩn hoá tên kênh
    raw.rename_channels(lambda x: x.replace("EEG ", ""))

    # loại đặc biệt
    raw.set_channel_types({
        "ECG ECG": "ecg",
        "A2-A1": "misc"
    })

    # gán montage chuẩn, bỏ qua kênh lạ
    raw.set_montage("standard_1020", on_missing="ignore")

    # Preprocess
    raw = preprocess.bandpass_filter(raw)

    # ICA
    ica = ica_utils.run_ica(raw)
    raw_clean = ica_utils.apply_ica(raw, ica)

    # Features
    psd, freqs = psd_feature.compute_psd(raw_clean)

    data = raw_clean.get_data()
    sfreq = raw_clean.info["sfreq"]

    time_features = features.extract_features(data, sfreq)
    print("Extracted features:", time_features)

    # Plots
    viz.save_raw_plot(raw_clean, filepath, outdir)
    viz.save_psd_plot(raw_clean, filepath, outdir)
    viz.save_ica_components(ica, raw_clean, filepath, outdir)

    return {'psd': psd, 'freqs': freqs}
