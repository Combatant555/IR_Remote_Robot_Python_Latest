
from motor_control import forward, backward, left, right, stop, cleanup
from ir_listener import get_key
import time

try:
    print("IR Robot Started...")
    while True:
        key = get_key()
        if key == "KEY_UP":
            forward()
        elif key == "KEY_DOWN":
            backward()
        elif key == "KEY_LEFT":
            left()
        elif key == "KEY_RIGHT":
            right()
        elif key == "KEY_OK":
            stop()
        time.sleep(0.1)

except KeyboardInterrupt:
    cleanup()
