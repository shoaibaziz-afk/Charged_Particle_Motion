# Charged Particle Motion Simulation in Electromagnetic Fields

## 🚀 Overview

This project simulates the motion of a charged particle under the influence of electric and magnetic fields using the Lorentz force equation. The simulation numerically integrates the particle’s trajectory and visualizes its motion in 3D space.

This work is motivated by applications in **plasma physics, electric propulsion, and space diagnostics systems** such as Faraday probes and ExB (Wien filter) analyzers.

---

## 🧠 Physics Background

The motion of a charged particle is governed by the Lorentz force:

F = q (E + v × B)

This leads to the equation of motion:

a = (q/m) (E + v × B)

Where:

* q = charge of the particle
* m = mass of the particle
* E = electric field
* B = magnetic field
* v = velocity of the particle

---

## ⚙️ Features

* Numerical simulation of charged particle motion
* 3D trajectory visualization using matplotlib
* Configurable electric and magnetic fields
* Demonstration of:

  * Cyclotron motion (pure magnetic field)
  * Helical trajectories
  * Foundation for E × B drift studies

---

## 🛠️ Tech Stack

* Python
* NumPy
* Matplotlib

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

Create a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows
```

Install dependencies:

```bash
pip install numpy matplotlib
```

---

## ▶️ Running the Simulation

Run the Python script:

```bash
python main.py
```

A 3D plot will appear showing the trajectory of the charged particle.

---

## 🔍 Expected Behavior

* With only a magnetic field (B ≠ 0, E = 0):

  * The particle undergoes circular or helical motion (cyclotron motion)

* By introducing an electric field:

  * The particle exhibits drift behavior (E × B drift)

---

## 📈 Future Improvements

* Simulation of multiple particles (plasma beam)
* Velocity distribution (Maxwellian initialization)
* Animation of particle trajectories
* Implementation of diagnostic models:

  * Faraday Probe (current collection)
  * Retarding Potential Analyzer (energy filtering)
  * ExB velocity filter simulation
* Comparison with analytical solutions

---

## 🎯 Applications

* Electric propulsion systems
* Plasma diagnostics
* Space environment modeling
* Charged particle dynamics in electromagnetic fields

---

## 👨‍🚀 Author

Shoaib Aziz
Space Systems Engineer
Interested in electric propulsion, plasma diagnostics, and spacecraft systems

---

## 📌 Note

This project is a foundational step toward simulating plasma diagnostic hardware and experimental systems used in space propulsion research.

