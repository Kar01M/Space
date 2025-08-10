import pygame
import sys
import random
from math import sqrt

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other_vector): #+ z lewej strony
        return Vector(self.x + other_vector.x, self.y + other_vector.y)
    def __iadd__(self, other_vector):
        self.x += other_vector.x
        self.y += other_vector.y
        return self
    def __str__(self):
        return '[{}, {}]'.format(self.x, self.y)
    def len(self):
        return sqrt(self.x**2 + self.y**2)
    def __mul__(self, k):   #* z lewej strony
        return Vector(self.x*k, self.y*k)
    def __rmul__(self, k):   #* z prawej strony
        return Vector(self.x*k, self.y*k)
    def __sub__(self, other_vector):    #- z lewej strony
        return Vector(self.x - other_vector.x, self.y - other_vector.y)
    
class Point_Obj:
    def __init__(self, x, y, color=0xFF0000, radius=5):
        self.color = color
        self.radius = radius
        self.r = Vector(x, y)           # wektor wodzący
        self.v = Vector(0, 0)           # prędkość
        self.a = Vector(0, 0)           # przyśpieszenie
        self.m = 1                      # masa
        self.F = Vector(0, 0)
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.r.x, self.r.y), self.radius)
    def refresh(self):
        self.a = self.F*(1/self.m)
        self.v += self.a
        self.r += self.v
    def __str__(self):
        return 'Point_Obj: [{}, {}]'.format(self.r.x, self.r.y)

class Space:
    def __init__(self, *points):
        self.points = []
        self.points.extend(points)
    def add_points(self, *points):
        self.points.extend(points)
    def add_random_points(self, OX, OY, n):
        for i in range(n):
            self.points.append(Point_Obj(random.uniform(0, OX), random.uniform(0, OY)))
    def draw(self, screen):
        for i in self.points:
            i.draw(screen)
    def refresh(self):
        for i in self.points:
            i.refresh()
    def apply_gravity(self, G):
        for i in range(len(self.points)):
            sum_force = Vector(0, 0)
            for j in range(len(self.points)):
                if i==j: continue
                else:
                    sum_force += ((G*self.points[i].m*self.points[j].m) / ((self.points[j].r - self.points[i].r).len()**3)) * (self.points[j].r - self.points[i].r)
            self.points[i].F = sum_force
    def info(self, file=sys.stdout):
        print(10*'-', 'Info', 10*'-', file=file)
        for i in self.points:
            print(i, file=file)
            print('\tF: {}'.format(i.F), file=file)
            print('\tv: {}'.format(i.v), file=file)

if __name__ == '__main__':
    p1 = Point_Obj(100, 100)
    p2 = Point_Obj(200, 100)
    space = Space(p1, p2)
    print(p1.F, p2.F)
    space.apply_gravity(1)
    print(p1.F, p2.F)
    









        
