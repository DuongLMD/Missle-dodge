# Inspired by Tech w Tim and space shooter // Notes are added by LMD PTIT for better understanding although some of them are quite obvious 
# Special thanks to noir9407 for helping me with the background issue
# LMD PTIT - First attemp to create a simple game 
# Missle dodge - Dodge the missle and survive as long as you can , there will be more features added later if i have time 
# 25/09/2025 - The game is still in development , 
import pygame
import time
import random
import os
pygame.init()
print("Game started!") # First i import the core thing called pygame and time for the game timer and random generator
WIDTH, HEIGHT = 1000 , 800 # The number are in pixel 
WIN = pygame.display.set_mode((WIDTH,HEIGHT)) # This is the window so that i can see how the game looks like 
pygame.display.set_caption("Missle dodge") # A cool name for a cool game 

img_path = r"C:\Users\Dell\Documents\GitHub\Project-1\image.png" # path 4 background img
BG = pygame.image.load(img_path).convert()         
BG = pygame.transform.smoothscale(BG, (WIDTH, HEIGHT))

clock = pygame.time.Clock() # Control game fps

def draw():
    WIN.blit(BG, (0, 0))
    pygame.display.update()

def main(): # Loop that keeps the game running
    run = True 

    while run: # If run = true , the game will run , if run = false , the game will stop
        clock.tick(60) # Fps = 60
        for event in pygame.event.get(): # Check for events that happen inside the game
            if event.type == pygame.QUIT: # Check for closing the game window
                run = False # The run will end as the player close the game
                break # I break the run here cause theres no reason to run loop if the game is closed
        draw() # Call the draw funcition in order to draw the background

    pygame.quit() # Which will exit the game
    print("Game closed!") # This line of code is to clarify that the game is closed

if __name__ == "__main__": # Checking if this file is being run directly yes , noted to remove when importing 
    main()
