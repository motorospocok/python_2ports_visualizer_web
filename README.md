# Antenna Wave Visualizer

A Flask-based web application for visualizing dual-port antenna wave propagation in 3D using Three.js.

## Features

- Real-time 3D animation of electromagnetic waves from two antenna ports
- Configurable amplitude and polarization angle per port
- Adjustable phase difference between ports
- Resultant (superimposed) wave display
- Toggle visibility of individual wave traces
- Pause / resume animation
- Interactive 3D orbit controls (rotate, zoom, pan)

## How It Works

The backend computes 60 animation frames using NumPy. Each frame calculates the Y and Z components of two sinusoidal waves propagating along the X axis, based on the given amplitudes, polarization angles, and phase offset. The resultant wave is the vector sum of the two ports.

The frontend renders the waves as 3D lines using Three.js with `OrbitControls` for interactive navigation.

## Requirements

- Python 3.8+
- Flask
- NumPy

Install dependencies:

```bash
pip install flask numpy
```

## Usage

```bash
python pythn_2ports_web.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Parameters

| Parameter | Description | Default |
|---|---|---|
| Amplitude (Port 1) | Wave amplitude of port 1 | 1.0 |
| Polarization angle (Port 1) | Polarization angle in degrees | 45° |
| Amplitude (Port 2) | Wave amplitude of port 2 | 1.0 |
| Polarization angle (Port 2) | Polarization angle in degrees | -45° |
| Phase difference (Δφ) | Phase offset between the two ports | 90° |

## Project Structure

```
python_2ports_visual_web/
├── pythn_2ports_web.py   # Flask backend
└── templates/
    └── index.html        # Frontend (Three.js 3D visualization)
```
