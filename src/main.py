import wfdb
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.signal import butter, filtfilt, find_peaks

# Load data
def load_ecg(path):
    record = wfdb.rdrecord(path)
    return record.p_signal[:, 0], record.fs

# Filter
def bandpass_filter(signal, fs):
    lowcut = 0.5
    highcut = 40

    nyquist = 0.5 * fs

    b, a = butter(
        N=4,
        Wn=[lowcut / nyquist, highcut / nyquist],
        btype="band"
    )

    return filtfilt(b, a, signal)

# R-Peak Detection
def detect_r_peaks(signal, fs):
    peaks, _ = find_peaks(
        signal,
        height=0.6 * np.max(signal),
        distance=int(0.5 * fs)
    )

    return peaks

# Calculate heart rate
def calculate_heart_rate(peaks, signal_length, fs):
    return len(peaks) * 60 / (signal_length / fs)

# Calculate RR Intervals
def calculate_rr_intervals(peaks, fs):
    rr_intervals = np.diff(peaks) / fs
    mean_rr_interval = np.mean(rr_intervals)

    return rr_intervals, mean_rr_interval

def main():
    raw_ecg, fs = load_ecg("../data/100")
    duration = len(raw_ecg) / fs
    duration_min = duration / 60

    filtered_ecg = bandpass_filter(raw_ecg, fs)

    peaks = detect_r_peaks(filtered_ecg, fs)
    heart_rate = calculate_heart_rate(peaks, len(filtered_ecg), fs)

    rr_intervals, mean_rr_interval = calculate_rr_intervals(peaks, fs)

    results = {
        "duration_s": duration,
        "sampling_rate_hz": fs,
        "detected_beats": len(peaks),
        "heart_rate_bpm": round(heart_rate, 1)
    }

    Path("../results").mkdir(
        parents=True,
        exist_ok=True
    )

    pd.DataFrame([results]).to_csv(
        "../results/summary.csv",
        index=False
    )

    pd.DataFrame({"rr_interval_s": rr_intervals}).to_csv(
        "../results/rr_intervals.csv",
        index=False
    )

    print("------------------")
    print("ECG SIGNAL SUMMARY")
    print("------------------")
    print(f"Duration: {duration_min:.1f} min")
    print(f"Sampling Rate: {fs} Hz")
    print(f"Detected Beats: {len(peaks)}")
    print(f"Mean RR Interval: {mean_rr_interval:.3f} s")
    print(f"Average Heart Rate: {heart_rate:.1f} BPM")

if __name__ == "__main__":
    main()
