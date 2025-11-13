import pgzrun, random, pyautogui, time
TITLE="gradient"
WIDTH,HEIGHT=pyautogui.size()
print(pyautogui.size())
Thanos=Actor("thanos.png")
Thanos.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
message="Kill THANOS!!!"

def draw():
    screen.fill("Purple")
    Thanos.draw()

def update():
    Thanos.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
    time.sleep(0.75)

def on_mouse_down(pos):
    global message

    if Thanos.collidepoint(pos):
         message="Good Job!"
         print(message)
pgzrun.go()