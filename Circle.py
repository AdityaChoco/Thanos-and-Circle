import pgzrun, random, pyautogui
TITLE="gradient"
WIDTH,HEIGHT=pyautogui.size()
print(pyautogui.size())
def draw():
    r,g,b,a=255,0,random.randint(0,255),0.1
    radius=WIDTH//2
    for i in range(200):
        
         screen.draw.circle((WIDTH/2,HEIGHT/2),radius,(r,g,b,a))
         r=r-10
         g=g+10
         if r<0:
              r=255
         if g>255:
              g=0
         radius=radius-5


   
pgzrun.go()