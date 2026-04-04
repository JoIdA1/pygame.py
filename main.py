from pygame import *
init()
WINDOW_SIZE = 1000,500
FPS = 60

screen = display.set_mode(WINDOW_SIZE)
clk = time.Clock()

running = True
lose = False

player =  Rect(0,0,100,100)
player.center = (500,250)

g_block = image.load("asset_level/full_h_block.png")
g_block = transform.scale(g_block,(30,500))
b_block = image.load("asset_level/medium_rock.png")
b_block = transform.scale(b_block,(400,500))

a_block = image.load("asset_level/full_g_block.png")
a_block = transform.scale(a_block,(400,200))
while running:
    for e in event.get():
        if e.type == QUIT:
            running = False

    screen.fill((180,180,180))
    screen.blit(g_block,(500,400))
    draw.rect(screen, (255,0,0), player)
    screen.blit(b_block,(50,150))
    screen.blit(a_block,(800,390))
    keys = key.get_pressed()    
    if keys[K_w]:
        player.y -= 5
    if keys[K_s]:
        player.y +=5
    if keys[K_a]:
        player.x -= 5
    if keys[K_d]:
        player.x += 5
    




    display.update()
    clk.tick(FPS)

