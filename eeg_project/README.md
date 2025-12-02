# EEG Project

Converted from notebooks into Python modules.

## Structure
- src/io_utils.py: load EDF signals
- src/preprocess.py: filters, rereference
- src/ica_utils.py: ICA decomposition and artifact removal
- src/features.py: PSD and band power extraction
- src/viz.py: plotting
- src/pipeline.py: orchestrator
- main.py: entry CLI

## Usage
Install requirements:
```bash
pip install -r requirements.txt
```

Run pipeline on EDF file:
```bash
python main.py --input data/file.edf --outdir results
```
