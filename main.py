from pygame import *
init()
WINDOW_W, WINDOW_H = 500,500
FPS = 60
screen = display.set_mode((WINDOW_W,WINDOW_H))
clk = time.Clock()

running = True
lose = False

while running:
    for e in event.get():
        if  e.type == QUIT:
                running = False

        screen.fill((180,180,180))

        clk.tick(FPS)
        display.flip()

quit()

