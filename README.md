<h1 align="center">🤖 Moving Robot</h1>

<p align="center">
  <i>A terminal-based robot navigation simulator in Python: load a map, inspect obstacles, and guide the robot to its destination.</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Interface-CLI-1a1b27?style=for-the-badge&logo=windowsterminal&logoColor=white" alt="CLI"/>
  <img src="https://img.shields.io/badge/dependencies-none-2E8B57?style=for-the-badge" alt="No dependencies"/>
</p>

---

## 📖 About

**Moving Robot** reads a grid map from a text file and lets you explore it from an interactive console menu. You can view the map, see an encoded version of it, count obstacles, drive the robot manually, or watch it solve the course automatically.

> 💡 Want a graphical version? Check out **[First_Tkinter_Project](https://github.com/DiasDias106/First_Tkinter_Project)**, which builds on this same project with a Tkinter GUI.

## 🗺️ Map Format

Maps are plain-text grids where `.` is free space and `#` is an obstacle:

```
. . # . . # # . . .
. # . . . . . . . .
. . . # . . . # . .
# . . . . . . . . .
```

## 🎮 Menu Options

| Option | Description |
|:------:|-------------|
| **1** | View the original map |
| **2** | View the encoded map (alternative symbols) |
| **3** | Count obstacles and list their positions (row / column) |
| **4** | **Robot game**: drive the robot with <kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd> until you reach the destination |
| **5** | **Automatic mode**: the robot walks through the course and shows the solution |
| **6** | Exit |

If the robot runs into an obstacle you get a warning and can try again.

## 🚀 Getting Started

### Requirements
- Python **3.6+** (no external libraries)

### Run
```bash
git clone https://github.com/DiasDias106/Moving_Robot.git
cd Moving_Robot/robot_in_moviment/project_robot
python Robot_main.py
```

> Run it from inside `project_robot/` so the script can find `mapa.txt`. Edit `mapa.txt` to create your own maps.

## 📁 Project Structure

```
robot_in_moviment/project_robot/
├── Robot_main.py   # Menu, map parsing, obstacle detection and robot movement
└── mapa.txt        # Map file (10x10 grid)
```

## 🧠 Concepts Practised

- File I/O and text parsing into 2D lists
- Grid traversal and collision detection
- Input handling and menu-driven program flow
- Simple automatic path walking

## 📜 License

Distributed under the terms of the [LICENSE](LICENSE) file in this repository.

---

<p align="center">Made by <a href="https://github.com/DiasDias106">Francisco Dias</a></p>
