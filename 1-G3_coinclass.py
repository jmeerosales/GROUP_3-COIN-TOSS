import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ==========================
# DARK THEME
# ==========================
plt.style.use("dark_background")

# ==========================
# DATA
# ==========================
coin1 = np.array([
1,1,1,0,1,0,1,1,1,0,
1,0,1,1,1,0,1,1,0,1,
0,1,0,1,1,0,1,0,1,0,
1,1,1,1,1,0,1,0,1,0,
1,0,1,0,1,1,1,1,1,1,
0,1,1,0,1,0,1,1,1,1,
0,1,1,0,1,0,1,1,0,1,
0,1,0,0,1,1,1,0,0,0,
0,0,0,0,0,0,0,0,0,0,
0,0,0,0,0,0,0,0,0,0
])

coin2 = np.array([
0,0,1,0,1,1,0,1,1,0,
0,0,0,0,1,0,1,1,0,0,
1,0,1,1,1,1,0,1,1,1,
0,0,0,0,0,1,0,0,0,0,
1,1,1,0,0,1,1,1,1,1,
1,0,0,1,0,1,0,1,0,1,
0,1,0,1,1,1,1,1,1,1,
1,1,0,0,1,0,0,0,0,0,
0,1,1,1,0,1,0,1,0,1,
0,1,0,1,0,1,1,1,0,0
])

n = 100

# ==========================
# CALCULATIONS
# ==========================
coin1_heads = np.cumsum(coin1)
coin1_tails = np.arange(1, n+1) - coin1_heads
coin1_diff  = coin1_heads - coin1_tails

coin2_heads = np.cumsum(coin2)
coin2_tails = np.arange(1, n+1) - coin2_heads
coin2_diff  = coin2_heads - coin2_tails

# ==========================
# FIGURE SETUP
# ==========================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
fig.suptitle("Coin Classification of Group 3", fontsize=16, fontweight='bold')

for ax in (ax1, ax2):
    ax.set_xlim(0, n)
    ax.set_ylim(-60, 100)

    # Subtle grid
    ax.grid(True, linestyle="--", linewidth=0.5, alpha=0.2)

    # Zero reference line
    ax.axhline(0, linewidth=1, alpha=0.3)

    ax.set_xlabel("Toss Number")
    ax.set_ylabel("Count")

ax1.set_title("1 Peso Coin", fontsize=14)
ax2.set_title("10 Peso Coin", fontsize=14)


# ==========================
# Neon Colors
# ==========================
color_heads = "#00F5FF"   # cyan
color_tails = "#FF4CFF"   # magenta
color_diff  = "#FFD700"   # gold

# Glow effect (draw thick transparent line under main line)
def neon_line(ax, color):
    ax.plot([], [], color=color, linewidth=8, alpha=0.15)  # glow layer
    main_line, = ax.plot([], [], color=color, linewidth=2.5)
    return main_line

c1_h = neon_line(ax1, color_heads)
c1_t = neon_line(ax1, color_tails)
c1_d = neon_line(ax1, color_diff)

c2_h = neon_line(ax2, color_heads)
c2_t = neon_line(ax2, color_tails)
c2_d = neon_line(ax2, color_diff)

ax1.legend(handles=[c1_h, c1_t, c1_d], labels=["Heads", "Tails", "Difference"])
ax2.legend(handles=[c2_h, c2_t, c2_d], labels=["Heads", "Tails", "Difference"])


# ==========================
# ANIMATION
# ==========================
def update(frame):
    x = range(frame)

    c1_h.set_data(x, coin1_heads[:frame])
    c1_t.set_data(x, coin1_tails[:frame])
    c1_d.set_data(x, coin1_diff[:frame])

    c2_h.set_data(x, coin2_heads[:frame])
    c2_t.set_data(x, coin2_tails[:frame])
    c2_d.set_data(x, coin2_diff[:frame])

    return c1_h, c1_t, c1_d, c2_h, c2_t, c2_d

ani = FuncAnimation(fig, update, frames=n, interval=100)

plt.tight_layout()
plt.show()
