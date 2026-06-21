# ECG Signal Explorer

## Overview

A Python based biomedical signal processing project that demonstrates ECG analysis using the MIT-BIH Arrhythmia Database. The project loads and pre processes ECG recordings, detects R-peaks, estimates heart rate, and calculates RR intervals.

## Dataset

This project uses Record 100 from the MIT-BIH Arrhythmia Database provided by PhysioNet.
- Sampling frequency: 360 Hz
- ECG lead used: MLII
- Recording duration: approximately 30 minutes

## Pipeline

1. Load ECG recording using the WFDB library.
2. Select the MLII lead for analysis.
3. Apply a 0.5–40 Hz Butterworth bandpass filter.
4. Detect R-peaks using SciPy's find_peaks.
5. Calculate RR intervals.
6. Estimate average heart rate.
   
A 0.5–40 Hz Butterworth bandpass filter was applied to reduce baseline wander and high-frequency noise while preserving the ECG waveform.
   
## Results

The ECG processing pipeline successfully detected heartbeats and calculated physiologically meaningful metrics from the recording.

Generated outputs include:

- Average heart rate (BPM)
- RR intervals
- Peak detection visualization
- Signal preprocessing comparison
  
## Example Outputs

### Raw ECG Signal

![Raw ECG Signal](results/raw_ecg_10s.png)

### Filtered Signal

![Filtered Signal](results/filtered_ecg.png)

### R-Peak Detection

![R-Peak Detection](results/peak_detection.png)

## Technologies

- Python
- NumPy
- SciPy
- Pandas
- Matplotlib
- WFDB
- Jupyter Notebook
- Podman / Docker

## Running the project

Install dependencies:
```
pip install -r requirements.txt
```
Run the analysis
```
python src/main.py
```
Open the notebook
```
jupyter lab
```

### Running with Docker
```
podman build -t ecg-explorer .
podman run -p 8888:8888 ecg-explorer
```

Then open the URL displayed in the terminal to access Jupyter Lab.