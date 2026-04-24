import math
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# Arm segment lengths
L1 = 5
L2 = 3

def compute_positions(t1_deg, t2_deg):
    """Compute the x and y coordinates of the robot arm joints."""
    # Convert degrees to radians
    t1 = math.radians(t1_deg)
    t2 = math.radians(t2_deg)
    
    # Base coordinates
    x0, y0 = 0, 0
    
    # Compute joint 1 position (end of link 1)
    x1 = x0 + L1 * math.cos(t1)
    y1 = y0 + L1 * math.sin(t1)
    
    # Compute end-effector position (end of link 2)
    # theta2 is relative to link 1
    absolute_theta2 = t1 + t2
    x2 = x1 + L2 * math.cos(absolute_theta2)
    y2 = y1 + L2 * math.sin(absolute_theta2)
    
    return [x0, x1, x2], [y0, y1, y2]

# Initial angles in degrees
init_theta1 = 45.0
init_theta2 = 30.0

# Create the main figure
fig, ax = plt.subplots(figsize=(7, 7))

# Adjust the main plot to make room for sliders at the bottom
plt.subplots_adjust(bottom=0.25)

# Get initial positions
x_coords, y_coords = compute_positions(init_theta1, init_theta2)

# Plot elements - we keep references to them so we can update their data later
arm_line, = ax.plot(x_coords, y_coords, '-o', linewidth=4, markersize=10, color='blue', label='Robot Links')
base_point, = ax.plot(x_coords[0], y_coords[0], 'ks', markersize=12, label='Base (0,0)')
end_point, = ax.plot(x_coords[2], y_coords[2], 'r*', markersize=15, label='End Effector')

# Formatting the plot
max_reach = L1 + L2 + 1
ax.set_xlim(-max_reach, max_reach)
ax.set_ylim(-max_reach, max_reach)
ax.grid(True, linestyle='--', alpha=0.7)
ax.axhline(0, color='black', linewidth=1)
ax.axvline(0, color='black', linewidth=1)
ax.set_xlabel('X Position')
ax.set_ylabel('Y Position')
ax.set_title(f'Interactive 2-Link Robot Arm\n$\\theta_1 = {init_theta1:.1f}^\\circ$, $\\theta_2 = {init_theta2:.1f}^\\circ$')
ax.legend()
ax.set_aspect('equal', adjustable='box')

# Define slider axes [left, bottom, width, height]
ax_theta1 = plt.axes([0.2, 0.1, 0.65, 0.03])
ax_theta2 = plt.axes([0.2, 0.05, 0.65, 0.03])

# Create the sliders
slider_theta1 = Slider(
    ax=ax_theta1,
    label='Theta 1 (°)',
    valmin=-180.0,
    valmax=180.0,
    valinit=init_theta1,
)

slider_theta2 = Slider(
    ax=ax_theta2,
    label='Theta 2 (°)',
    valmin=-180.0,
    valmax=180.0,
    valinit=init_theta2,
)

# Update function to be called when sliders are changed
def update(val):
    t1_deg = slider_theta1.val
    t2_deg = slider_theta2.val
    
    xs, ys = compute_positions(t1_deg, t2_deg)
    
    # Update the x and y data of the arm and end effector
    arm_line.set_xdata(xs)
    arm_line.set_ydata(ys)
    
    end_point.set_xdata([xs[2]])
    end_point.set_ydata([ys[2]])
    
    # Update title to show current angles
    ax.set_title(f'Interactive 2-Link Robot Arm\n$\\theta_1 = {t1_deg:.1f}^\\circ$, $\\theta_2 = {t2_deg:.1f}^\\circ$')
    
    # Redraw the figure
    fig.canvas.draw_idle()

# Register the update function with each slider
slider_theta1.on_changed(update)
slider_theta2.on_changed(update)

if __name__ == "__main__":
    plt.show()
