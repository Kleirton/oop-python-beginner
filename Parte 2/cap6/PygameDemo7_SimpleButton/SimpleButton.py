import pygame
from pygame.locals import *
from pathlib import Path

class BotaoSimples:
    # usando paara traçar o estado do botão
    ESTADO_REPOUSO = 'repouso' # o botão está para cima, o mouse não está sobre o botão
    ESTADO_ARMADO = 'armado' # o botão está para baixo, o mouse está sobre o botão
    ESTADO_DESARMADO = 'desarmado' # clicou para baixo no botão, deslizou para fora

    def __init__(self, janela, loc, cima, baixo):
        dirBase = Path(__file__).resolve().parent
        self.janela = janela
        self.loc = loc
        self.cima = pygame.image.load(f'{dirBase}/{cima}')
        self.baixo = pygame.image.load(f'{dirBase}/{baixo}')

        # Obtendo um react do botão (usado para verificar que o mouse está em cima do botão)

        self.rect = self.cima.get_rect()
        self.rect.x = loc[0] # Definindo a coordenada x do objeto react
        self.rect.y = loc[1] # Definindo a coordenada y do objeto react

        self.estado = BotaoSimples.ESTADO_REPOUSO

    def lidarEvento(self, objEvento):
        # Este método irá retornar True se o usuário clicar no botão
        # Normalmente retornar False. 

        if objEvento.type not in (MOUSEMOTION, MOUSEBUTTONUP, MOUSEBUTTONDOWN):
            # O botão apenas se importa com evento relacionado ao mouse
            return False
        
        pontoDoEventoRectBotao = self.rect.collidepoint(objEvento.pos)


        if self.estado == BotaoSimples.ESTADO_REPOUSO:
            if (objEvento.type == MOUSEBUTTONDOWN) and pontoDoEventoRectBotao:
                self.estado = BotaoSimples.ESTADO_ARMADO

        elif self.estado == BotaoSimples.ESTADO_ARMADO:
            if (objEvento.type == MOUSEBUTTONUP) and pontoDoEventoRectBotao:
                self.estado = BotaoSimples.ESTADO_REPOUSO
                return True # foi clicado!
            
            if (objEvento.type == MOUSEMOTION) and (not pontoDoEventoRectBotao):
                self.estado = BotaoSimples.ESTADO_DESARMADO
        
        elif self.estado == BotaoSimples.ESTADO_DESARMADO:
            if pontoDoEventoRectBotao:
                self.estado = BotaoSimples.ESTADO_ARMADO
            elif objEvento.type == MOUSEBUTTONUP:
                self.estado = BotaoSimples.ESTADO_REPOUSO
        
        return False
    
    def desenhar(self):
        # Desenhando os botões para aparecerem na tela
        if self.estado == BotaoSimples.ESTADO_ARMADO:
            self.janela.blit(self.baixo, self.loc)
        
        else: # em repouso ou desarmado
            self.janela.blit(self.cima, self.loc)
       