"""Helper to download a Kaggle dataset using the kaggle API.
Usage:
1. Install kaggle package: pip install kaggle
2. Place your Kaggle API token at ~/.kaggle/kaggle.json or set environment variables.
3. Run:
   python download_kaggle_dataset.py --dataset "kmader/skin-cancer-mnist-ham10000" --output "ml_model/data"
Replace the --dataset value with the Kaggle dataset slug you want.
"""
import argparse
import os
import subprocess
import sys

def run_command(cmd):
    print("[kaggle] Running:", " ".join(cmd))
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(proc.stdout)
    if proc.returncode != 0:
        print(proc.stderr, file=sys.stderr)
        raise SystemExit(proc.returncode)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dataset", required=True, help="Kaggle dataset slug, e.g. kmader/skin-cancer-mnist-ham10000")
    p.add_argument("--output", default=os.path.join("ml_model","data"), help="Output folder to extract dataset into")
    args = p.parse_args()

    out = os.path.abspath(args.output)
    os.makedirs(out, exist_ok=True)

    tmp = os.path.abspath("tmp_kaggle_download")
    os.makedirs(tmp, exist_ok=True)

    run_command(["kaggle", "datasets", "download", "-d", args.dataset, "-p", tmp, "--unzip"])

    print(f"[kaggle] Dataset downloaded and unpacked into {out}")

if __name__ == "__main__":
    main()
