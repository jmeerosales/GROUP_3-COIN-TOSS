import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ==========================
# DARK THEME
# ==========================
plt.style.use("dark_background")

# ==========================
# DATA (HEADS=1, TAILS=0)
# ==========================
coin1 = np.array([
1,1,1,0,1,0,1,1,1,0,1,0,1,1,1,0,1,1,0,1,
0,1,0,1,1,0,1,0,1,0,1,1,1,1,1,0,1,0,1,0,
1,0,1,0,1,1,1,1,1,1,0,1,1,0,1,0,1,1,1,1,
0,1,1,0,1,0,1,1,0,1,0,1,0,0,1,1,1,0,0,0,
0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
0,0,0,0,0,0,0,0,0,0
])

coin2 = np.array([
0,0,1,0,1,1,0,1,1,0,0,0,0,0,1,0,1,1,0,0,
1,0,1,1,1,1,0,1,1,1,0,0,0,0,0,1,0,0,0,0,
1,1,1,0,0,1,1,1,1,1,1,0,0,1,0,1,0,1,0,1,
0,1,0,1,1,1,1,1,1,1,1,1,0,0,1,0,0,0,0,0,
0,1,1,1,0,1,0,1,0,1,0,1,0,1,1,1,1,0,1,0,
1,0,1,0,1,0,1,0,1,0
])

n = 100

# ==========================
# COMBINE HEADS AND TAILS
# ==========================
combined_heads = np.where((coin1 + coin2) >= 1, 1, 0)
combined_tails = 1 - combined_heads
cum_heads = np.cumsum(combined_heads)
cum_tails = np.cumsum(combined_tails)
diff = cum_heads - cum_tails

# ==========================
# FIGURE SETUP
# ==========================
fig, ax = plt.subplots(1, 1, figsize=(10, 6))
fig.suptitle("Combined Heads and Tails of Group 3", fontsize=16, fontweight='bold')
ax.set_xlim(0, n)
ax.set_ylim(-20, 100)
ax.grid(True, linestyle="--", linewidth=0.5, alpha=0.2)
ax.axhline(0, linewidth=1, alpha=0.3)
ax.set_xlabel("Toss Number")
ax.set_ylabel("Count")


# ==========================
# NEON COLORS
# ==========================
color_heads = "#00F5FF"   # cyan
color_tails = "#FF4CFF"   # magenta
color_diff  = "#FFD700"   # gold

def neon_line(ax, color):
    ax.plot([], [], color=color, linewidth=8, alpha=0.15)  # glow layer
    main_line, = ax.plot([], [], color=color, linewidth=2.5)
    return main_line

line_heads = neon_line(ax, color_heads)
line_tails = neon_line(ax, color_tails)
line_diff  = neon_line(ax, color_diff)

ax.legend(handles=[line_heads, line_tails, line_diff],
          labels=["Heads", "Tails", "Difference"])

# ==========================
# ANIMATION
# ==========================
def update(frame):
    x = range(frame)
    line_heads.set_data(x, cum_heads[:frame])
    line_tails.set_data(x, cum_tails[:frame])
    line_diff.set_data(x, diff[:frame])
    return line_heads, line_tails, line_diff

ani = FuncAnimation(fig, update, frames=n, interval=100)

plt.tight_layout()
plt.show()
