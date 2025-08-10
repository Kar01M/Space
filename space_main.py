import space_classes as sc

# space setup
OX, OY = 600, 400
space = sc.Space()

#space.add_random_points(OX, OY, 100)
point1 = sc.Point_Obj(250, 200, color='blue')
point1.v.y = -sc.sqrt(10*10000/100)
point2 = sc.Point_Obj(350, 200, color='red')
point2.m = 10000
space.add_points(point1, point2)

# pygame setup
sc.pygame.init()
screen = sc.pygame.display.set_mode((OX, OY))
clock = sc.pygame.time.Clock()
running = True

# main loop
while running:
    for event in sc.pygame.event.get():
        if event.type == sc.pygame.QUIT:
            running = False

    screen.fill('grey')
    space.draw(screen)
    space.apply_gravity(10)
    space.refresh()

    # show info
    space.info(open('space_info.txt', 'a'))
    
    sc.pygame.display.flip()
    clock.tick(60)
    #sc.pygame.time.delay(3000)

sc.pygame.quit()
