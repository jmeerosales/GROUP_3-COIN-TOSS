import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.lines import Line2D
from matplotlib.widgets import Button
import time

plt.style.use("dark_background")

# =========================
# WOOD CANVAS COIN DATA
# =========================
wcoin1A = np.array([
0,1,0,1,1,1,1,0,1,0,
1,0,1,1,0,1,1,1,0,1,
1,1,0,0,1,1,1,1,1,1,
0,1,1,1,0,0,1,1,0,0,
0,1,0,0,1,1,1,1,0,1,
0,0,1,0,0,1,0,1,1,0,
0,0,1,0,1,1,0,1,1,1,
0,1,1,1,1,0,1,0,1,0,
0,1,0,1,1,0,1,1,0,1,
0,0,1,1,0,1,1,0,1,0,
1,1,0,0,1,1,0,1,1,0,
1,0,1,0,1,1,0,1,0,1,
1,0,0,1,1,0,0,1,1,0,
0,0,1,1,0,0,0,1,1,0,
0,0,1,0,0,0,1,1,0,1,
0,1,0,1,1,1,1,0,1,0
])

wcoin1B = np.array([
1,0,1,0,0,0,0,1,0,1,
0,1,0,0,1,0,0,0,1,0,
0,0,1,0,0,0,0,0,0,1,
0,0,0,1,1,0,0,1,1,1,
0,1,1,0,0,0,0,1,0,1,
1,0,1,1,0,1,1,0,1,0,
0,0,1,1,0,1,0,0,0,1,
1,1,0,1,1,0,1,0,0,1,
0,0,0,1,0,0,0,0,1,0,
0,1,0,0,1,0,0,1,0,0,
1,0,0,0,1,0,0,0,1,1,
0,0,1,0,1,0,1,0,1,0,
0,1,0,0,1,0,0,1,0,1,
0,1,0,0,1,0,0,1,1,0,
0,0,1,0,1,1,0,0,0,0,
1,0,0,1,0,1,0,1,1,1
])

wcoinDos = np.array([
1,0,1,0,0,1,0,1,0,0,
0,1,1,1,0,1,1,0,0,1,
0,0,1,0,0,1,0,1,1,1,
0,1,0,0,0,1,1,0,0,0,
1,0,1,1,0,1,1,0,1,0,
0,0,0,1,1,1,0,0,0,1,
0,0,1,1,1,1,0,1,1,0,
0,0,1,0,1,0,0,0,0,1,
1,0,1,1,0,1,1,1,0,0,
0,0,1,1,1,0,0,0,0,0
])

wcoin5A = np.array([
1,1,1,0,0,1,1,1,0,1,
0,1,0,0,1,0,0,0,0,0,
1,1,1,1,0,1,0,1,0,1,
1,0,1,1,0,0,0,1,1,1,
0,0,0,0,1,1,1,0,0,1,
0,1,1,0,1,0,1,1,1,1,
1,1,0,0,1,0,1,1,1,1,
0,0,1,1,0,0,1,0,0,1,
1,1,0,1,0,1,1,1,0,0,
0,1,0,0,0,1,0,1,0,1,
0,1,0,1,1,0,1,1,0,1,
0,1,1,0,0,1,1,0,1,1,
0,1,0,1,1,0,0,0,1,1,
0,0,0,0,1,1,0,1,0,0,
0,0,1,0,0,0,1,1,0,1,
0,1,0,1,1,1,1,1,0,0,
1,0,1,1,0,1,1,0,1,1,
0,0,1,1,1,0,1,1,1,0,
0,1,0,1,0,1,0,1,0,0,
0,1,0,1,1,1,1,1,0,0,
1,1,1,0,0,1,1,1,0,1,
0,1,0,0,1,1,1,1,0,1,
1,0,1,0,0,1,1,0,1,0,
0,0,0,1,1,1,1,0,1,1,
0,0,0,1,0,1,0,1,0,1,
1,1,1,1,1,0,0,1,1,1,
0,0,1,1,1,0,0,1,1,1,
0,1,0,1,0,0,1,1,1
])

wcoin5B = np.array([
0,1,0,1,0,0,1,0,0,1,
0,1,1,1,0,1,1,1,1,0,
1,0,1,0,0,1,0,1,0,0,
0,1,1,1,0,0,1,0,0,1,
0,1,1,0,0,1,1,1,0,1,
1,1,0,0,1,0,0,1,0,0,
1,0,0,0,1,0,1,0,1,0,
1,1,0,0,1,1,0,1,1,1,
0,1,1,1,1,0,0,1,1,0,
1,1,1,0,1,1,0,0,0,0,
0,1,1,1,1,1,0,1,1,0,
1,0,1,1,0,0,0,1,1,1,
0,0,0,1,1,0,1,0,0,1,
1,0,0,0,1,1,1,0,1,0,
0,1,0,0,0,0,1,0,1,1,
0,1,0,0,0,1,1,0,0,0,
1,1,0,1,1,0,0,0,1,0,
0,0,1,1,0,1,1,0,1,1,
1,0,0,0,0,1,0,0,0,0,
1,0,1,0,0,1,1,0,0,1,
0,1,0
])

wcoin10A = np.array([
0,0,1,0,1,1,0,1,1,0,
0,0,0,0,1,0,1,1,0,0,
1,0,1,1,1,1,0,1,1,1,
0,0,0,0,0,1,0,0,0,0,
1,1,1,0,0,1,1,1,1,1,
1,0,0,1,0,1,0,1,0,1,
0,1,0,1,1,1,1,1,1,1,
1,1,0,0,1,0,0,0,0,0,
0,1,1,1,0,1,0,1,0,1,
0,1,0,1,0,1,1,1,0,0,
1,1,0,1,0,0,0,0,1,1,
0,0,1,0,1,1,0,0,0,1,
1,1,1,1,1,1,1,1,1,1,
0,1,1,0,0,0,0,1,0,0,
0,1,0,1,1,0,1,1,0,0,
1,1,0,1,0,0,1,1,0,0,
0,1,0,1,0,0,1,1,1,0,
0,1,1,0,0,1,1,0,0,0,
1,0,1,0,0,1,0,1,0,0,
1,0,0,0,0,1,1,1,1,0
])

wcoin10B = np.array([
0,1,0,1,0,0,1,0,0,1,
0,1,1,1,0,1,1,1,1,0,
1,0,1,0,0,1,0,1,0,0,
0,1,1,1,0,0,1,0,0,1,
0,1,1,0,0,1,1,1,0,1,
1,1,0,0,1,0,0,1,0,0,
0,1,0,1,0,1,1,0,0,1,
1,0,1,1,1,0,1,1,1,1,
0,0,1,1,0,1,1,1,0,1,
1,0,1,1,1,0,1,1
])

wcoin20 = np.array([
0,0,1,1,0,0,0,1,0,1,
1,0,0,1,1,0,0,0,0,0,
1,0,1,0,1,0,1,0,1,0,
1,0,0,0,0,0,1,0,1,0,
0,1,1,0,0,0,1,1,0,0,
1,1,1,1,0,0,1,1,0,0,
1,1,0,0,1,1,1,0,1,0,
0,0,1,0,0,1,0,1,1,1,
0,0,0,1,1,0,0,1,1,1,
1,1,1,0,1,1,1
])

# =========================
# Coins list and animation speeds
# =========================
coins = [wcoin1A, wcoin1B, wcoinDos, wcoin5A, wcoin5B, wcoin10A, wcoin10B, wcoin20]
speeds = [5,5,5,5,5,5,5,5]
n_coins = len(coins)

# =========================
# Setup figure
# =========================
fig, axes = plt.subplots(2, 4, figsize=(16, 8))
axes = axes.flatten()
plt.subplots_adjust(wspace=0.3, hspace=0.4, top=0.88)  # leave space for main title
fig.suptitle("Wood Surface", fontsize=16, fontweight='bold')

cum_data = []
lines = []
original_positions = []

coin_names = ["Coin 1A", "Coin 1B", "Coin Dos", "Coin 5A", "Coin 5B", "Coin 10A", "Coin 10B", "Coin 20"] 

for i, coin in enumerate(coins):
    ax = axes[i]
    original_positions.append(ax.get_position())
    
    n = len(coin)
    heads = np.cumsum(coin)
    tails = np.arange(1, n+1) - heads
    diff = heads - tails
    cum_data.append((heads, tails, diff))
    
    ax.grid(True, linestyle="--", linewidth=0.5, alpha=0.3)
    ax.axhline(0, linewidth=1, alpha=0.4)
    ax.set_xlim(0, n)
    limit = n // 2
    ax.set_ylim(-limit, limit)
    ax.set_title(coin_names[i], fontsize=12)
    
    ax.set_xlabel("Flips", fontsize=10)
    ax.set_ylabel("Count", fontsize=10)
    
    # Custom Colors
    h_line = ax.plot([], [], color="#00F5FF", linewidth=2.5)[0]
    t_line = ax.plot([], [], color="#FF4CFF", linewidth=2.5)[0]
    d_line = ax.plot([], [], color="#FFD700", linewidth=2.5)[0]
    lines.append((h_line, t_line, d_line))
    
    legend_lines = [
        Line2D([0],[0],color="#00F5FF",lw=2.5),
        Line2D([0],[0],color="#FF4CFF",lw=2.5),
        Line2D([0],[0],color="#FFD700",lw=2.5)
    ]
    ax.legend(legend_lines, ["Heads","Tails","Diff"], loc="upper right", fontsize=8)

# =========================
# Animation Control
# =========================
frame_counters = [0]*n_coins
pause_counter = 0
pause_max = 150

zoomed_ax = None
zoomed_index = None

# =========================
# Animation Function
# =========================
def update(frame):
    global frame_counters, pause_counter
    
    max_n = [len(c) for c in coins]
    
    if all(fc >= n for fc, n in zip(frame_counters, max_n)):
        pause_counter += 1
        if pause_counter > pause_max:
            frame_counters = [0]*n_coins
            pause_counter = 0
        return [line for triple in lines for line in triple]
    
    for i, (coin, speed) in enumerate(zip(coins, speeds)):
        index = frame_counters[i]
        n = len(coin)
        
        x = np.arange(min(index, n))
        heads, tails, diff = cum_data[i]
        h_line, t_line, d_line = lines[i]
        
        h_line.set_data(x, heads[:len(x)])
        t_line.set_data(x, tails[:len(x)])
        d_line.set_data(x, diff[:len(x)])
        
        frame_counters[i] += speed
    
    return [line for triple in lines for line in triple]

ani = FuncAnimation(fig, update, interval=30, blit=False)

# =========================
# BACK Button (LEFT SIDE)
# =========================
home_button_ax = plt.axes([0.02, 0.92, 0.1, 0.05])
home_button = Button(home_button_ax, 'BACK', color='maroon', hovercolor='black')
home_button_ax.set_visible(False)

# =========================
# Zoom on Click
# =========================
def on_click(event):
    global zoomed_ax, zoomed_index, frame_counters
    
    for i, ax in enumerate(axes):
        if event.inaxes == ax:
            zoomed_ax = ax
            zoomed_index = i
            
            frame_counters[i] = 0
            
            for j, a in enumerate(axes):
                if j != i:
                    a.set_visible(False)
            
            ax.set_position([0.05, 0.05, 0.9, 0.85])
            home_button_ax.set_visible(True)
            
            fig.canvas.draw_idle()
            break

# =========================
# Return to Grid
# =========================
def go_home(event):
    global zoomed_ax, zoomed_index
    
    if zoomed_ax:
        for i, ax in enumerate(axes):
            ax.set_visible(True)
            ax.set_position(original_positions[i])
        
        home_button_ax.set_visible(False)
        zoomed_ax = None
        zoomed_index = None
        
        fig.canvas.draw_idle()

fig.canvas.mpl_connect('button_press_event', on_click)
home_button.on_clicked(go_home)

plt.show()
