Rocket Thrust Vector Control (TVC) & PID Simulation

A Python-based physics simulation demonstrating vertical takeoff and landing (VTOL) stabilization using **Thrust Vector Control (TVC)** and dual **PID controllers**. 

This project simulates a rocket starting at an initial tilt (e.g., 20 degrees off-vertical) and floating at a set height, utilizing a gimbaled engine for attitude correction and variable thrust for altitude hold.

---

🚀 **Features**

**Attitude Control (Pitch/Angle):** Uses a PID controller to calculate the required engine gimbal angle (`delta`) to keep the rocket upright.

**Altitude Control (Height/Thrust):** Uses a second PID controller paired with a gravity compensation (hover feed-forward) baseline to reach and hold a target altitude.

**Physics Integration:** Simulates real-world dynamics including gravity, mass, rotational inertia, lever arm distance, and 2D kinematics using Euler integration.

**Visualizations:** Generates time-series graphs for rocket angle, altitude, gimbal displacement, and thrust using Matplotlib.

---

**Assumptions**:

the rocket is a **uniform rod**

no air resistance (cuz i cant be asked)

gravity is consistent at all altitudes

idk...
