from engine import *
from shapes import *
import pygame as pg
import random, time

pg.init()

width, height = 1280, 720
screen = pg.display.set_mode((width, height))
colours = ["red", "green", "blue", "purple", "orange"]
clock = pg.time.Clock()

class Player(Polygon):
    def __init__(self, pos, pts, m, d, imm=0, clr='yellow', tag='player'):
        super().__init__(pos, pts, m, d, imm, clr, tag)

    def update(self, dt):
        mouse = np.array(pg.mouse.get_pos(), float)
        self.f += (mouse - self.pos) * self.m * 20
        super().update(dt)

n = 20
polygons = []
g = [0, 2000000]

player = Player([640, 360], [[0, 1], [0.951, 0.309], [0.588, -0.809], [-0.588, -0.809], [-0.951, 0.309]], 15000, 1, 0)
rotwall = Polygon([770, 400], [[0, 0], [0, 2], [1, 3], [1, 0]], 10000, 1, 1, "darkgray")
wall1 = Polygon([640, 0], [[0, 0], [0, 50], [5000, 50], [5000, 0]], 50000, 1, 2, "darkgray")
wall2 = Polygon([640, height], [[0, 0], [0, 50], [5000, 50], [5000, 0]], 50000, 1, 2, "darkgray")
wall3 = Polygon([0, 360], [[0, 0], [0, 5000], [50, 5000], [50, 0]], 50000, 1, 2, "darkgray")
wall4 = Polygon([width, 360], [[0, 0], [0, 5000], [50, 5000], [50, 0]], 50000, 1, 2, "darkgray")

polygons.append(player)
polygons.append(rotwall)
polygons.append(wall1)
polygons.append(wall2)
polygons.append(wall3)
polygons.append(wall4)

for i in range(n):
    p = Polygon([300, 300], random.choice([square, pentagon, idk1, idk2, idk3]), random.randint(5000, 7000), 1, 0, random.choice(colours))
    polygons.append(p)

def update_polygons(dt):
    for p in polygons:
        p.f += g
        p.update(dt)

def handle_collisions():
    for i in range(len(polygons)):
        for j in range(i + 1, len(polygons)):
            collision(polygons[i], polygons[j])

def draw_polygons():
    for p in polygons:
        if p.tag == "player":
            mouse = np.array(pg.mouse.get_pos(), float)
            pg.draw.line(screen, "brown", p.pos, mouse, 10)
            pg.draw.circle(screen, "red", mouse, 5)
        pg.draw.polygon(screen, p.clr, p.pts + p.pos)
        pg.draw.polygon(screen, "gray", p.pts + p.pos, 5)
        if p.imm == 1: pg.draw.circle(screen, "gray", p.pos, 5)

lt = time.time()
xt = False

while True:
    dt = time.time() - lt
    lt = time.time()
    for event in pg.event.get():
        if event.type == pg.QUIT:
            xt = True
    if xt: break
    update_polygons(dt)
    handle_collisions()
    screen.fill((50, 0, 50))
    draw_polygons()
    pg.display.flip()

pg.quit()