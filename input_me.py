import pygame
from enum import Enum

# Player input handler

class KS(Enum):
    NOTPRESSED = 0  # Key is up
    PRESSED = 1     # Key is down for the first frame
    HOLD = 2        # Key is down for >1 frame

# WASD/Arrow keys - Player movement
# Debug 0-9 - Debug switches
# Esc - Exit
class InputManager:
    def __init__(self):
        self.up = KS.NOTPRESSED
        self.down = KS.NOTPRESSED
        self.left = KS.NOTPRESSED
        self.right = KS.NOTPRESSED
        self.esc = KS.NOTPRESSED
        self.debug1 =  KS.NOTPRESSED
        self.debug2 =  KS.NOTPRESSED
        self.debug3 =  KS.NOTPRESSED
        self.debug4 =  KS.NOTPRESSED
        self.debug5 =  KS.NOTPRESSED
        self.debug6 =  KS.NOTPRESSED
        self.debug7 =  KS.NOTPRESSED
        self.debug8 =  KS.NOTPRESSED
        self.debug9 =  KS.NOTPRESSED
        self.debug0 =  KS.NOTPRESSED
        return

    def GetInput(self):
        if pygame.key.get_pressed()[pygame.K_w] or pygame.key.get_pressed()[pygame.K_UP]:
            self.up = KS(min(self.up.value+1,2))
        else:
            self.up = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_s] or pygame.key.get_pressed()[pygame.K_DOWN]:
            self.down = KS(min(self.down.value+1,2))
        else:
            self.down = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_a] or pygame.key.get_pressed()[pygame.K_LEFT]:
            self.left = KS(min(self.left.value+1,2))
        else:
            self.left = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_d] or pygame.key.get_pressed()[pygame.K_RIGHT]:
            self.right = KS(min(self.right.value+1,2))
        else:
            self.right = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_ESCAPE]:
            self.esc = KS(min(self.esc.value+1,2))
        else:
            self.esc = KS.NOTPRESSED

        # Debug keys

        if pygame.key.get_pressed()[pygame.K_1]:
            self.debug1 = KS(min(self.debug1.value+1,2))
        else:
            self.debug1 = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_2]:
            self.debug2 = KS(min(self.debug2.value+1,2))
        else:
            self.debug2 = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_3]:
            self.debug3 = KS(min(self.debug3.value+1,2))
        else:
            self.debug3 = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_4]:
            self.debug4 = KS(min(self.debug4.value+1,2))
        else:
            self.debug4 = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_5]:
            self.debug5 = KS(min(self.debug5.value+1,2))
        else:
            self.debug5 = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_6]:
            self.debug6 = KS(min(self.debug6.value+1,2))
        else:
            self.debug6 = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_7]:
            self.debug7 = KS(min(self.debug7.value+1,2))
        else:
            self.debug7 = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_8]:
            self.debug8 = KS(min(self.debug8.value+1,2))
        else:
            self.debug8 = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_9]:
            self.debug9 = KS(min(self.debug9.value+1,2))
        else:
            self.debug9 = KS.NOTPRESSED

        if pygame.key.get_pressed()[pygame.K_0]:
            self.debug0 = KS(min(self.debug0.value+1,2))
        else:
            self.debug0 = KS.NOTPRESSED

        return