#Instead of adding settings through the code, let's write a module called settings that contains a class called settings to store all the settings in one place. 

class Settings():
      """ A clsss to store all settings for Alien Invation. """
      def __init__(self):
            """ Inatialize the game's settings. """

            #Screen settings 
            self.screen_width=1200
            self.screen_height=800
            self.bg_color=(0, 0, 255)
            self.ship_speed_factor=1.5
            
            