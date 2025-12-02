import matplotlib.pyplot as plt
import os
import datetime

def _unique_name(base, suffix, outdir):
    """Tạo tên file duy nhất từ tên input + suffix + timestamp."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    return os.path.join(outdir, f"{base}_{suffix}_{timestamp}.png")

def save_raw_plot(raw, input_file, outdir):
    base = os.path.splitext(os.path.basename(input_file))[0]
    outpath = _unique_name(base, "raw", outdir)
    fig = raw.plot(show=False)
    fig.savefig(outpath)
    plt.close(fig)
    print(f"Raw plot saved to {outpath}")

def save_psd_plot(raw, input_file, outdir, fmin=0.1, fmax=80):
    base = os.path.splitext(os.path.basename(input_file))[0]
    outpath = _unique_name(base, "psd", outdir)
    fig = raw.plot_psd(fmin=fmin, fmax=fmax, show=False)
    fig.savefig(outpath)
    plt.close(fig)
    print(f"PSD plot saved to {outpath}")

def save_ica_components(ica, raw, input_file, outdir):
    base = os.path.splitext(os.path.basename(input_file))[0]
    fig = ica.plot_components(show=False)
    if isinstance(fig, list):
        for i, f in enumerate(fig):
            outpath = _unique_name(base, f"ica_comp{i}", outdir)
            f.savefig(outpath)
            plt.close(f)
            print(f"ICA component {i} plot saved to {outpath}")
    else:
        outpath = _unique_name(base, "ica_components", outdir)
        fig.savefig(outpath)
        plt.close(fig)
        print(f"ICA components plot saved to {outpath}")

