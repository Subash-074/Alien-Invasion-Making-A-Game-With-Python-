import sys
import pygame
from settings import Settings
from ship import Ship
import game_functions as gf

def run_game():
    # Initialize game and create a screen object.
    pygame.init()#start the pygame engine 
    ai_settings = Settings()#load settings 
    screen = pygame.display.set_mode((ai_settings.screen_width, ai_settings.screen_height))#create the window
    pygame.display.set_caption("Alien Invasion")#window title 

    # Make a ship
    ship = Ship(ai_settings,screen)#create the ship object 

    # Start the main loop for the game
    while True:
        gf.check_events(ship)
        ship.update()
        gf.update_screen(ai_settings, screen, ship)

run_game()