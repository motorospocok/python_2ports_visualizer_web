from flask import Flask, render_template, request, jsonify
import numpy as np

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/compute", methods=["POST"])
def compute():
    data = request.json
    A1        = float(data.get("A1", 1.0))
    pol1_deg  = float(data.get("pol1", 45.0))
    A2        = float(data.get("A2", 1.0))
    pol2_deg  = float(data.get("pol2", -45.0))
    phase_deg = float(data.get("phase", 90.0))
    n_frames  = 60

    phase = np.radians(phase_deg)
    p1    = np.radians(pol1_deg)
    p2    = np.radians(pol2_deg)
    x     = np.linspace(0, 4 * np.pi, 300)
    t_vals = np.linspace(0, 2 * np.pi, n_frames, endpoint=False)

    frames = []
    for t in t_vals:
        y1 = A1 * np.sin(x - t) * np.cos(p1)
        z1 = A1 * np.sin(x - t) * np.sin(p1)
        y2 = A2 * np.sin(x - t + phase) * np.cos(p2)
        z2 = A2 * np.sin(x - t + phase) * np.sin(p2)
        frames.append({
            "y1": y1.tolist(), "z1": z1.tolist(),
            "y2": y2.tolist(), "z2": z2.tolist(),
            "yr": (y1 + y2).tolist(), "zr": (z1 + z2).tolist()
        })

    return jsonify(x=x.tolist(), frames=frames)

if __name__ == "__main__":
    app.run(debug=True)
