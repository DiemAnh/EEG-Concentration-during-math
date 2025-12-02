import argparse
from src import pipeline

def main():
    parser = argparse.ArgumentParser(description='EEG RunAll Pipeline')
    parser.add_argument('--input', type=str, required=True, help='EDF input file')
    parser.add_argument('--outdir', type=str, default='results', help='Output directory')
    args = parser.parse_args()

    results = pipeline.run_pipeline(args.input, args.outdir)
    print('Pipeline finished. Results saved to', args.outdir)

if __name__ == '__main__':
    main()
