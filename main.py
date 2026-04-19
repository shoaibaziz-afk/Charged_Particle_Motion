import numpy as np
import matplotlib.pyplot as plt

# Constants
q = 1.6e-19   # charge (C)
m = 9.11e-31  # mass (kg)

# Fields
E = np.array([0, 0, 0])        # Electric field
B = np.array([0, 0, 1])        # Magnetic field (z-direction)

# Initial conditions
v = np.array([1e5, 0, 0])      # initial velocity
r = np.array([0, 0, 0])        # initial position

dt = 1e-9
steps = 2000

positions = []

for _ in range(steps):
    positions.append(r.copy())
    
    # Lorentz force
    F = q * (E + np.cross(v, B))
    a = F / m
    
    # Update velocity and position
    v = v + a * dt
    r = r + v * dt

positions = np.array(positions)

# Plot trajectory
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
ax.plot(positions[:,0], positions[:,1], positions[:,2])
ax.set_title("Charged Particle Trajectory")
plt.show()