#OOP - Object Oriented Programming
#step 1: Creating blueprint (class) of the object
#step 2: Follow the blueprint (class) to create the actual object
#a class contains properties (size, color, etc) and functions

#creating rectangle as an object
#every rectangle has these properties: Width, Height, Color and Coordinates
#the function for the rectangle is to draw

import pygame

#initialising pygame engine
pygame.init()

#setting up the screen

WIDTH = 800
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH,HEIGHT))

#adding screen title
pygame.display.set_caption("Rectangle class")

#blueprint (class) 
class Rectangle():
    #setting properties using constructor function called __init__
    
    def __init__(self):
        self.width = 75
        self.height = 150
        self.color = (255,0,0)
        self.x = WIDTH/2
        self.y = HEIGHT/2
        self.surface = screen
    
    def draw_rect(self):
        pygame.draw.rect(self.surface, self.color, (self.x,self.y,self.width,self.height))


#creating rectangle object using the blueprint
redrect = Rectangle()

#keeping window open
running = True
while running:
    #filling the screen color
    screen.fill((255,255,255))

    #drawing redrect object on the screen
    redrect.draw_rect()
    #getting all the events and checking for quit event
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #updating window screen
    pygame.display.update()

#stopping pygame from running
pygame.quit()