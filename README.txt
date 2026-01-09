
IR REMOTE CONTROLLED ROBOT – PYTHON VERSION (LATEST)
==================================================

This project controls a robotic car using a TV IR remote with Python.
It is designed for Raspberry Pi and works with latest Python (3.10+),
VS Code, and PyCharm.

HARDWARE REQUIRED
-----------------
- Raspberry Pi 3 / 4
- IR Receiver Module (VS1838B / TSOP1738)
- L298N Motor Driver
- DC Motors + Chassis
- TV IR Remote
- Battery Pack
- Jumper Wires

SOFTWARE REQUIRED
-----------------
- Python 3.10 or later
- VS Code or PyCharm
- LIRC (Linux Infrared Remote Control)

PROJECT STRUCTURE
-----------------
IR_Remote_Robot_Python/
│── main.py
│── motor_control.py
│── ir_listener.py
│── requirements.txt
│── README.txt

HOW IT WORKS
------------
1. TV remote sends IR signal
2. IR receiver captures signal
3. LIRC decodes button presses
4. Python program maps buttons to motor movement

CONTROLS
--------
KEY_UP     -> Forward
KEY_DOWN   -> Backward
KEY_LEFT   -> Left
KEY_RIGHT  -> Right
KEY_OK     -> Stop

AUTHOR
------
Waqas Nawaz
