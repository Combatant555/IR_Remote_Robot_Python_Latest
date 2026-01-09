
import lirc

sockid = lirc.init("robot", blocking=False)

def get_key():
    code = lirc.nextcode()
    if code:
        return code[0]
    return None
