import pygame
from pygame.locals import *

class SimpleText():
    def __init__(self, window, loc, value, textColor):
        pygame.font.init()
        self.window = window
        self.loc = loc
        self.font = pygame.font.SysFont(None, 30)
        self.textColor = textColor
        self.text = None # para que a chamada a setText abaixo
        # force a criação da imagem do texto

        self.setValue(value) # Define o texto inicial para exibição
    
    def setValue(self, newText):
        if self.text == newText:
            return # Nada para mudar
        
        self.text = newText # Salva o novo texto
        self.textSurface = self.font.render(self.text, True, self.textColor)

    def draw(self):
        self.window.blit(self.textSurface, self.loc)