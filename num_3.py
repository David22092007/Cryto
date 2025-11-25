import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

file_path = "price.txt"

x_data = []
y_data = []

fig, ax = plt.subplots()
line, = ax.plot([], [], lw=2)

def init():
    ax.set_xlim(0, 10000000000)
    ax.set_ylim(0, 10000000000)
    return line,

def read_last_value():
    """Đọc giá trị mới nhất từ file."""
    try:
        with open(file_path, "r") as f:
            lines = f.readlines()
            if not lines:
                return None
            return float(lines[-1].strip())
    except:
        return None

def update(frame):
    value = read_last_value()
    if value is None:
        return line

    x_data.append(frame)
    y_data.append(value)

    x_plot = x_data[-1000:]
    y_plot = y_data[-5000:]

    line.set_data(x_plot, y_plot)
    ax.set_xlim(min(x_plot), max(x_plot))

    # --- AUTO-SCALE CHO DỮ LIỆU LỚN ---
    low = min(y_plot)
    high = max(y_plot)

    if high != low:
        padding = (high - low) * 0.1   # 10% padding
    else:
        padding = high * 0.1           # tránh chia zero

    ax.set_ylim(low - padding, high + padding)
    # ----------------------------------

    return line,


ani = FuncAnimation(fig, update, init_func=init, interval=200)
plt.show()
