# 2-Link Robot Arm Simulator

## Project Description
A simple, interactive 2-link robot arm kinematics simulator built with Python. This project calculates the forward kinematics of a standard 2-link robotic arm and visually plots the arm segments, joints, and end-effector in a 2D plane. The simulator provides a graphical interface with real-time sliders, allowing users to adjust the joint angles ($\theta_1$ and $\theta_2$) and immediately observe the arm's resulting movement and reach.

## Features
- **Forward Kinematics**: Computes the exact (x, y) coordinates for the base, intermediate joint, and end-effector based on specified angles.
- **Interactive GUI**: Features Matplotlib sliders for real-time, fluid control over the joint angles, supporting a full range from -180° to 180°.
- **Dynamic Rendering**: Efficiently updates the visual plot data rather than redrawing the entire figure, ensuring a responsive user experience.
- **Clear Visualizations**: Distinctly highlights the base and end-effector, and enforces an equal aspect ratio to prevent artificial stretching of the robot's links.

## Tech Stack
- **Language**: Python 3.x
- **Libraries**:
  - `matplotlib`: Used for rendering the 2D plot and providing the interactive slider widgets.
  - `math`: Used for core trigonometric calculations (sine, cosine) and degree-to-radian conversions.

## How to Run the Project

1. **Clone the repository**:
   ```bash
   git clone https://github.com/bezboss20/robot_arm_simulator.git
   cd robot_arm_simulator
   ```

2. **Install the dependencies**:
   Ensure you have Python installed. The only external dependency required is `matplotlib`.
   ```bash
   pip install matplotlib
   ```

3. **Run the simulator**:
   Execute the script using Python:
   ```bash
   python robot_arm.py
   ```

4. **Interact**:
   A window will appear displaying the robotic arm. Use the sliders at the bottom of the screen to manipulate $\theta_1$ (base angle) and $\theta_2$ (second link angle relative to the first) and watch the arm move!
