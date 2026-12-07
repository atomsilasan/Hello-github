
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

# ==========================
# 1. Wave parameters
# ==========================
A = 1.0                  # Amplitude (m)
wavelength = 4.0         # Wavelength (m)
frequency = 1.0          # Frequency (Hz)

k = 2 * np.pi / wavelength
omega = 2 * np.pi * frequency
period = 1 / frequency

# ==========================
# 2. Position of particles
# ==========================
x = np.linspace(0, 12, 1000)

particle_x = np.arange(0, 12.01, 0.5)

# ==========================
# 3. Figure setup
# ==========================
fig, ax = plt.subplots(figsize=(10, 4))

ax.set_xlim(0, 12)
ax.set_ylim(-1.5, 1.5)

ax.set_xlabel("Position, x (m)")
ax.set_ylabel("Displacement, y (m)")
ax.set_title("A Travelling Transverse Wave")

ax.axhline(0, color="gray", linewidth=0.8)
ax.grid(alpha=0.3)

# Wave curve
wave_line, = ax.plot(
    [], [], color="royalblue", linewidth=2,
    label="Wave"
)

# Particles of the medium
particles, = ax.plot(
    [], [], "o", color="crimson",
    markersize=5, label="Particles"
)

# Equilibrium positions
ax.scatter(
    particle_x,
    np.zeros_like(particle_x),
    color="gray", s=12, alpha=0.4,
    label="Equilibrium positions"
)

ax.legend(loc="upper right")

# ==========================
# 4. Animation update
# ==========================
def update(frame):

    t = frame / 30

    # Travelling wave
    y = A * np.sin(k * x - omega * t)

    wave_line.set_data(x, y)

    # Particle displacement
    particle_y = A * np.sin(
        k * particle_x - omega * t
    )

    particles.set_data(
        particle_x,
        particle_y
    )

    return wave_line, particles


# ==========================
# 5. Create animation
# ==========================
fps = 30
frames = int(fps * period * 2)

ani = FuncAnimation(
    fig,
    update,
    frames=frames,
    interval=1000/fps,
    blit=True
)

# ==========================
# 6. Save as GIF
# ==========================
ani.save(
    "sine_wave.gif",
    writer=PillowWriter(fps=fps)
)

plt.show()
