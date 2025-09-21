import pygame, sys, ctypes, os, random
from input_me import *

class Monster:
    
    def __init__(self,type,world,x,y):
        global vocation

        self.type = type
        self.world = world
        self.x = x
        self.y = y
        self.startx = x
        self.starty = y
        self.moving = False
        self.xoffset = 0
        self.yoffset = 0
        self.movetimer = 0
        self.dead = False
        self.damagetimer = 0

        if type == "bug":
            self.hp = 20
            self.maxhp = self.hp
            self.sd = mbsd
            self.wd = mbwd
            self.sr = mbsr
            self.wr = mbwr
            self.sl = mbsl
            self.wl = mbwl
            self.su = mbsu
            self.wu = mbwu
            self.attack = 10
            self.attackanim = attack2
            self.drop = potion
            self.xp = 1

        if type == "skeleton":
            self.hp = 120
            self.maxhp = self.hp
            self.sd = mssd
            self.wd = mswd
            self.sr = mssr
            self.wr = mswr
            self.sl = mssl
            self.wl = mswl
            self.su = mssu
            self.wu = mswu
            self.attack = 20
            self.attackanim = attack4
            if vocation:
                self.drop = helmet
            else:
                self.drop = hood
            self.xp = 3

        if type == "lizard":
            self.hp = 60
            self.maxhp = self.hp
            self.sd = mlsd
            self.wd = mlwd
            self.sr = mlsr
            self.wr = mlwr
            self.sl = mlsl
            self.wl = mlwl
            self.su = mlsu
            self.wu = mlwu
            self.attack = 15
            self.attackanim = attack3
            self.drop = hammer
            self.xp = 2

        if type == "oculus":
            self.hp = 240
            self.maxhp = self.hp
            self.sd = mosd
            self.wd = mowd
            self.sr = mosr
            self.wr = mowr
            self.sl = mosl
            self.wl = mowl
            self.su = mosu
            self.wu = mowu
            self.attack = 30
            self.attackanim = attack1
            self.drop = axe
            self.xp = 4

        self.csprite = self.sd
        self.lastsprite = self.sd

def handleLevel(xp):
    global playerxp, playerlevel, oldplayerlevel, handleNotif, playermaxhp, playermaxmana
    playerxp += xp
    newlevel = 0
    # print(playerlevel)
    # print(playerxp)
    if playerxp >= 1 and playerxp < 4 and playerlevel == 1:
        playerlevel = 2
        oldplayerlevel = 2
        playermaxhp += 10
        playermaxmana += 10
        handleNotif(blank, 2)
    elif playerxp >= 4 and playerxp < 8 and playerlevel < 3:
        playerlevel = 3
        oldplayerlevel = 2
        playermaxhp += 10
        playermaxmana += 10
        handleNotif(blank, 3)
    elif playerxp >= 8 and playerxp < 17 and playerlevel < 4:
        playerlevel = 4
        handleNotif(blank, 4)
        playermaxhp += 10
        playermaxmana += 10
    elif playerxp >= 17 and oldplayerlevel < 5:
        playerlevel = 5
        playermaxhp += 10
        playermaxmana += 10
        handleNotif(blank, 5)
    else:
        pass

def getCoords(x,y): # Returns tile coordinates in sprites.png
    return (x*66,y*66,60,60)

def handleNotif(movetile, level = 0):
    global notiftimer, notif
    if movetile == tree:
        notif = tref
    elif movetile in [vowd, vowr, vowl, vowu, vcll, vclr, vcul, vcur]:
        notif = wall
    elif movetile in [pwsd, pwsl, pwsr, pwsu]:
        notif = affection
    elif movetile in [pssd, pssl, pssr, pssu]:
        notif = affliction
    elif movetile == stlg:
        notif = stalagmiten
    elif movetile == watr:
        notif = water
    elif movetile == bush:
        notif = bshf
    elif movetile == sign and playery > 12:
        notif = danger
    elif movetile == sign and playery <= 12:
        notif = ponzu
    elif level==2:
        notif = level2
    elif level==3:
        notif = level3
    elif level==4:
        notif = level4
    elif level==5:
        notif = level5
    else:
        notif = death
    notiftimer = 1

def addItem(item):
    global inventory, playerattack, playerdefense
    # print("handling item: " + str(item))
    if inventory[0] == blank and vocation == False and item == wand:
            inventory[0], item = item, inventory[0]
            playerattack = 3
    elif inventory[0] == blank and vocation == True and item == sword:
            inventory[0], item = item, inventory[0]
            playerattack = 1
    elif inventory[0] in [blank, sword] and vocation == True and item == hammer:
            inventory[0], item = item, inventory[0]
            playerattack = 2
    elif inventory[0] in [blank, sword, hammer] and vocation == True and item == axe:
            inventory[0], item = item, inventory[0]
            playerattack = 3
    i = 1
    if vocation == True and item in [helmet, chest, legs, amulet, ring, wshield]:
        playerdefense += 1
    elif vocation == False and item in [hood, chest, legs, amulet, ring, sshield]:
        playerdefense += 1
    else:
        while i <= 9:
            if inventory[i] == blank:
                inventory[i] = item
                break
            i += 1


    

framerate = 20
framecounter = 0
window_x = 606 - 1
window_y = 480 - 1

pygame.init()
clock = pygame.time.Clock()
keys = InputManager()
background_color = (208,229,208)

# Game window initialization
ctypes.windll.user32.SetProcessDPIAware()
infoObject = pygame.display.Info()
x = (ctypes.windll.user32.GetSystemMetrics(0) - window_x)/2
y = (ctypes.windll.user32.GetSystemMetrics(1) - window_y)/2
os.environ['SDL_VIDEO_WINDOW_POS'] = "%d,%d" % (x,y)
screen = pygame.display.set_mode((window_x, window_y))
pygame.display.set_caption("Tibia Micro Edition V0.1")
icon = pygame.image.load('assets/windowicon.png') 
pygame.display.set_icon(icon)

# Load graphics
scanlines = pygame.image.load("assets/scanlines.png")
# img = scanlines.copy()    # Recolor scanlines
# color_img = pygame.Surface(img.get_size(), pygame.SRCALPHA)
# color_img.fill((background_color[0], background_color[1], background_color[2], 0))
# img.blit(color_img, (0, 0), special_flags = pygame.BLEND_RGBA_ADD)
# scanlines = img

title = pygame.image.load("assets/title.png")
spritesheet = pygame.image.load("assets/sprites.png")
ui = pygame.image.load("assets/ui.png")

## Notifications
level5 = pygame.image.load("assets/level5.png")            # LEVEL 5!
level4 = pygame.image.load("assets/level4.png")            # LEVEL 4!
level3 = pygame.image.load("assets/level3.png")            # LEVEL 3!
level2 = pygame.image.load("assets/level2.png")            # LEVEL 2!
ponzu = pygame.image.load("assets/ponzu.png")              # BY PONZU
wall= pygame.image.load("assets/wall.png")                 # WALL
bshf= pygame.image.load("assets/bush.png")                 # BUSH
stalagmiten = pygame.image.load("assets/stalagmiten.png")  # STALAGMITEN
danger = pygame.image.load("assets/danger.png")            # DANGER! MONSTERS!
water= pygame.image.load("assets/water.png")               # WATER
tref=pygame.image.load("assets/tree.png")                  # TREE
affection = pygame.image.load("assets/affection.png")      # AFFECTION
affliction = pygame.image.load("assets/affliction.png")    # AFFLICTION
death = pygame.image.load("assets/dead.png")                # YOU DIED!

# Tile aliases
tree = (0,11)   # Tree
gras = (6,12)   # Grass
bush = (2,11)   # Bush
watr = (1,11)   # Water
stdd = (1,13)   # Stairs down, facing down
stud = (2,13)   # Stairs up, facing down
sign = (3,11)   # Sign
plyr = (6,9)    # Warrior
plar = (4,8)    # Wizard
stdr = (7,13)   # Stairs down, facing right
stur = (0,13)   # Stairs up, facing right
void = (5,11)   # Void
vowd = (6,11)   # Void wall, facing down
vowu = (7,11)   # Void wall, facing up
vowr = (0,12)   # Void wall, facing right
vowl = (1,12)   # Void wall, facing right
stlg = (4,11)   # Stalagmite
vcur = (3,12)   # Void corner, upper right
vclr = (5,12)   # Void corner, lower right
vcul = (2,12)   # Void corner, upper left
vcll = (4,12)   # Void corner, lower left

# Item tiles
wand = (3,2)
legs = (0,1)
amulet = (1,1)
wshield = (2,1)
ring = (3,1)
potion = (4,1)
sword = (0,2)
axe = (1,2)
hammer = (2,2)
hood = (4,2)
sshield = (5,2)
helmet = (6,2)
chest = (7,2)
blank = (5,1)

# Attack animations
attack1 = [(2,7),(3,7),(4,7)]
attack2 = [(5,7),(6,7),(7,7)]
attack3 = [(0,10),(1,10),(2,10)]
attack4 = [(3,10),(4,10),(5,10)]

pwsd = (4,9)    # Warrior standing, facing down
pwwd = (5,9)
pwsu = (0,9)
pwwu = (1,9)
pwsl = (6,9)
pwwl = (7,9)
pwsr = (2,9)
pwwr = (3,9)

pssd = (4,8)    # Sorcerer standing, facing down
pswd = (5,8)
pssu = (0,8)
pswu = (1,8)
pssl = (6,8)
pswl = (7,8)
pssr = (2,8)
pswr = (3,8)

mbsu = (0,3)    # Monster Bug Standing, facing Up
mbwu = (1,3)
mbsr = (2,3)
mbwr = (3,3)
mbsd = (4,3)
mbwd = (5,3)
mbsl = (6,3)
mbwl = (7,3)

mlsu = (0,4)    # Monster Lizardman Standing, facing Up
mlwu = (1,4)
mlsr = (2,4)
mlwr = (3,4)
mlsd = (4,4)
mlwd = (5,4)
mlsl = (6,4)
mlwl = (7,4)

mssu = (0,5)    # Monster Skeleton Standing, facing Up
mswu = (1,5)
mssr = (2,5)
mswr = (3,5)
mssd = (4,5)
mswd = (5,5)
mssl = (6,5)
mswl = (7,5)

mosu = (0,6)    # Monster Oculus Standing, facing Up
mowu = (1,6)
mosr = (2,6)
mowr = (3,6)
mosd = (4,6)
mowd = (5,6)
mosl = (6,6)
mowl = (7,6)

vocation = bool(random.getrandbits(1))
# vocation = True
# vocation = False
if vocation == True:
    pwr=pwwr    # Walking right
    psr=pwsr    # Standing right
    pwl=pwwl    # Walking left
    psl=pwsl    # Standing left
    pwu=pwwu    # Walking up
    psu=pwsu    # Standing up
    pwd=pwwd    # Walking down
    psd=pwsd    # Standing down
else:
    pwr=pswr
    psr=pssr
    pwl=pswl
    psl=pssl
    pwu=pswu
    psu=pssu
    pwd=pswd
    psd=pssd

# Healthbar segments
bar_segment = pygame.Surface((18,6))
bar_segment.fill(background_color)

# Map definition
overworld = [
    [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,wshield,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,watr,gras,watr,watr,gras,gras,gras,gras,gras,gras,gras,watr,watr,watr,watr,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,gras,gras,gras,gras,gras,gras,gras,bush,gras,gras,gras,gras,gras,gras,watr,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,gras,gras,gras,gras,gras,gras,gras,gras,tree,gras,gras,gras,gras,gras,gras,gras,gras,gras,watr,watr,watr,watr],
    [watr,watr,watr,sshield,gras,gras,bush,gras,gras,gras,stdd,gras,gras,gras,gras,tree,gras,gras,bush,gras,gras,gras,gras,watr,watr,watr],
    [watr,watr,watr,gras,gras,tree,gras,gras,gras,gras,gras,gras,gras,gras,gras,gras,gras,gras,gras,gras,plyr,gras,gras,watr,watr,watr],
    [watr,watr,watr,gras,gras,gras,gras,gras,gras,wand,gras,gras,gras,gras,gras,gras,sign,gras,gras,gras,gras,gras,gras,watr,watr,watr],
    [watr,watr,watr,watr,gras,gras,plar,gras,gras,gras,gras,gras,bush,gras,gras,sword,gras,gras,gras,gras,gras,gras,watr,watr,watr,watr],
    [watr,watr,watr,watr,gras,gras,gras,chest,gras,tree,gras,gras,gras,gras,gras,gras,bush,gras,gras,gras,gras,gras,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,gras,gras,gras,gras,gras,gras,gras,tree,gras,gras,gras,gras,gras,tree,gras,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,watr,watr,gras,gras,tree,gras,gras,gras,ring,gras,gras,gras,gras,gras,gras,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,watr,watr,gras,gras,gras,gras,gras,gras,gras,gras,gras,sign,gras,tree,gras,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,watr,watr,watr,gras,watr,watr,watr,gras,gras,gras,stdr,tree,gras,gras,watr,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,gras,gras,gras,gras,amulet,watr,watr,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
    [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr]
   ]

# overworld = [
#     [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,gras,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,watr,gras,watr,watr,gras,gras,gras,gras,gras,gras,gras,watr,watr,watr,watr,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,gras,gras,gras,gras,gras,gras,gras,bush,gras,gras,gras,gras,gras,gras,watr,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,gras,gras,gras,gras,gras,gras,gras,gras,tree,gras,gras,gras,gras,gras,gras,gras,gras,gras,watr,watr,watr,watr],
#     [watr,watr,watr,gras,gras,gras,bush,gras,gras,gras,stdd,gras,gras,gras,gras,tree,gras,gras,bush,gras,gras,gras,gras,watr,watr,watr],
#     [watr,watr,watr,gras,gras,tree,chest,gras,gras,gras,wand,gras,gras,gras,gras,gras,gras,gras,gras,gras,plyr,gras,gras,watr,watr,watr],
#     [watr,watr,watr,gras,gras,helmet,hood,wshield,sshield,legs,amulet,ring,gras,gras,gras,gras,sign,gras,gras,gras,gras,gras,gras,watr,watr,watr],
#     [watr,watr,watr,watr,gras,gras,plar,gras,gras,gras,gras,gras,bush,gras,gras,gras,gras,gras,gras,gras,gras,gras,watr,watr,watr,watr],
#     [watr,watr,watr,watr,gras,sword,hammer,axe,potion,potion,gras,gras,gras,gras,gras,gras,bush,gras,gras,gras,gras,gras,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,gras,gras,gras,gras,gras,gras,gras,tree,gras,gras,gras,gras,gras,tree,gras,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,watr,watr,gras,gras,tree,gras,gras,gras,gras,gras,gras,gras,gras,gras,gras,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,watr,watr,gras,gras,gras,gras,gras,gras,gras,gras,gras,sign,gras,tree,gras,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,watr,watr,watr,gras,watr,watr,watr,gras,gras,gras,stdr,tree,gras,gras,watr,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,gras,gras,gras,gras,gras,watr,watr,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr],
#     [watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr,watr]
#    ]

underworld = [
    [void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,vowd,vowd,vowd,void,void,void,void,void,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,vowr,gras,stud,gras,vowl,void,vowd,vowd,void,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,vowr,gras,gras,gras,vowl,vowr,gras,stlg,vowl,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,vowr,stlg,gras,gras,vcll,vclr,gras,gras,vowl,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,vcur,legs,gras,gras,gras,gras,vcul,void,void,vowd,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,vcur,gras,gras,vcul,vowu,vowd,vowd,vclr,gras,vcll,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,vowu,vowu,void,vclr,gras,gras,gras,gras,gras,vowl,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,void,vclr,gras,gras,gras,gras,gras,stlg,vowl,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,vowr,gras,gras,gras,gras,gras,gras,gras,vowl,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,vowr,gras,gras,stlg,stur,gras,gras,gras,vowl,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,vowr,gras,vcul,vcur,gras,gras,gras,vcul,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,void,vowu,void,void,vowu,vowu,vowu,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void],
    [void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void,void]
    ]

cworld = "overworld"    # Current world

overworld_surface = pygame.Surface((26*60,20*60))   # Make a surface for the game map
underworld_surface = pygame.Surface((26*60,20*60))

overworld_surface.fill(background_color)
underworld_surface.fill(background_color)

world_render = pygame.Surface((62*6,70*6))  # Game world window surface

items = [wand,sword,hammer,axe,helmet,hood,chest,legs,amulet,ring,sshield,wshield,potion]
bumpables = [tree, bush, watr, sign, stlg,
             vowd, vowl, vowr, vowu, vcll, vclr, vcul, vcur,
             pwsd, pwsr, pwsl, pwsu,
             pssd, pssl, pssr, pssu]

playerx = 13    # Player X position in the game world, from the left
playery = 9     # Player Y position in the game world, from the top

inventory = [blank,blank,blank,blank,blank,blank,blank,blank,blank,blank]
# inventory = [hammer,hammer,potion,sword,blank,blank,blank,blank,blank,blank]

nplayerx = 13   # Player position if move is allowed
nplayery = 9

xoffset = 0     # X offset for smooth scrolling
yoffset = 0     # Y offset for smooth scrolling

player = pygame.Surface((60,60))    # Surface for the player, always in the center of the game world window
cplayersprite = psd                 # Current player sprite, Player Standing facing Down by default
direction = "down"                  # Player default direction

level = 1

playerhp = 100
playermaxhp = 100
displayhp = 0       # For smooth healthbar movement

playerattack = 0
playerdefense = 0

playermana = 100
playermaxmana = 100
displaymana = 0

playerxp = 0
playerlevel = 1
oldplayerlevel = 1

enemyhp = 0
enemymaxhp = 0
displayenemyhp = 0
combattimer = 0
snaptoenemy = False

lastscreen = pygame.Surface((window_x,window_y))    # Set up copy of the whole screen, for ghosting effect
lastscreen.fill(background_color)

moving = False
transition = False
dead = False
combat = False

pdamagetimer = 0
edamageanim = attack1
pdamageanim = attack1

movetile = gras

ignoreheldup = False  # Ignore holding keys after transition
ignorehelddown = False
ignoreheldright = False
ignoreheldleft = False

movetimer = 0

transitiontimer = 0
transitionduration = int(20/framerate)*20

notiftimer = 0
notifduration = int(20/framerate)*40
notif = ponzu

deadtimer = 0   # TBD

lastbumped = (0,0)  # NOT tile index - x and y position of the last bumped tile

monsters = [Monster("bug", "overworld", 18, 11 ),
            Monster("bug", "overworld", 7, 6 ),
            Monster("skeleton", "underworld", 15, 9 ),
            Monster("lizard", "underworld", 11, 10 ),
            Monster("lizard", "overworld", 8, 12 ),
            Monster("oculus", "underworld", 18, 11 ),
            Monster("oculus", "underworld", 13, 16 )]

pygame.mixer.init()

title_m = pygame.mixer.Sound('assets/title.wav')
while framecounter<20:
    pygame.event.get()
    screen.fill(background_color)
    screen.blit(scanlines,(0,0))
    pygame.display.flip()
    framecounter+=1
    clock.tick(framerate)

while framecounter<130:
    pygame.event.get()
    keys.GetInput()
    if keys.esc != KS.NOTPRESSED:
        framecounter = 130
    if framecounter==24:
        pygame.mixer.Sound.play(title_m)
    screen.fill(background_color)
    screen.blit(title,(0,0))
    screen.blit(scanlines,(0,0))
    pygame.display.flip()
    framecounter+=1
    clock.tick(framerate)

# Begin main loop
while True:
    # print(str(combattimer) + " (Combat: " + str(combat) + ")")




    # Check which tiles are occupied by monsters
    omonsterpos = []
    umonsterpos = []
    for monster in monsters:
        if monster.world == "overworld":
            omonsterpos.append((monster.x,monster.y))
        else:
            umonsterpos.append((monster.x,monster.y))

    if combattimer <= 0:
        enemyhp = 0
        combat = False

    keys.GetInput()
    if keys.esc != KS.NOTPRESSED:
        pygame.quit()
        sys.exit()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    

    if playerhp <= 0 and not dead:
        dead = True
        deadtimer = 1
        handleNotif(blank)
        notiftimer = 0

    # Input processing

    if not dead and not transition and not moving:
    # Set player coordinates to check if movement is allowed
        if (keys.up == KS.HOLD and not ignoreheldup) or keys.up == KS.PRESSED:
            nplayerx = playerx
            nplayery = playery - 1
            direction = "up"
            ignoreheldup = False    # Player moved, stop ignoring held keys
            ignorehelddown = False
            ignoreheldright = False
            ignoreheldleft = False
            snaptoenemy = False

        elif (keys.down == KS.HOLD and not ignorehelddown) or keys.down == KS.PRESSED:
            nplayerx = playerx
            nplayery = playery + 1
            direction = "down"
            ignoreheldup = False
            ignorehelddown = False
            ignoreheldright = False
            ignoreheldleft = False
            snaptoenemy = False

        elif (keys.left == KS.HOLD and not ignoreheldleft) or keys.left == KS.PRESSED:
            nplayerx = playerx - 1
            nplayery = playery
            direction = "left"
            ignoreheldup = False
            ignorehelddown = False
            ignoreheldright = False
            ignoreheldleft = False
            snaptoenemy = False

        elif (keys.right == KS.HOLD and not ignoreheldright) or keys.right == KS.PRESSED:
            nplayerx = playerx + 1
            nplayery = playery
            direction = "right"
            ignoreheldup = False
            ignorehelddown = False
            ignoreheldright = False
            ignoreheldleft = False
            snaptoenemy = False
        else:
            nplayerx = playerx
            nplayery = playery


        if cworld == "overworld":
            movetile = overworld[nplayery][nplayerx]
        else:
            movetile = underworld[nplayery][nplayerx]

        if movetile in items:   # If item is on the ground, remove it, then proceed
            if cworld == "overworld":
                addItem(overworld[nplayery][nplayerx])
                overworld[nplayery][nplayerx] = gras
                movetile = gras
            else:
                addItem(underworld[nplayery][nplayerx])
                underworld[nplayery][nplayerx] = gras
                movetile = gras

        # Empty tile, approve movement
        if movetile == gras and (nplayerx!=playerx or nplayery!=playery) and ((cworld =="overworld" and (nplayerx, nplayery) not in omonsterpos) or (cworld !="overworld" and (nplayerx, nplayery) not in umonsterpos)):
            moving = True
            xoffset = (nplayerx - playerx) * (60)
            yoffset = (nplayery - playery) * (60)
            playerx = nplayerx
            playery = nplayery
        else:
            pass
            # Whatever it is that needs to be done if player is not moving

        if (cworld == "overworld" and (nplayerx, nplayery) in omonsterpos) or (cworld != "overworld" and (nplayerx, nplayery) in umonsterpos):
            for monster in monsters:
                combat = True
                combattimer = 120
                enemyhp = monster.hp
                enemymaxhp = monster.maxhp
                if playerx == monster.x and playery < monster.y:
                    monster.csprite = monster.sd
                if playerx == monster.x and playery < monster.y:
                    monster.csprite = monster.su
                if playerx < monster.x and playery == monster.y:
                    monster.csprite = monster.sl
                if playerx > monster.x and playery == monster.y:
                    monster.csprite = monster.sr

        if movetile in bumpables:
            if (nplayerx,nplayery) != lastbumped:
                lastbumped = (nplayerx, nplayery)
                handleNotif(movetile)

        if movetile in [stdd, stud, stdr, stur]:    # Entering stairs
            transition = True
            transitiontimer = 1
            notiftimer = 0 # Remove notification
            if movetile == stdr:
                ignoreheldleft = True # Ignore key inputs after transition
                cworld = "underworld"
                direction = "right"
                playerx = 17
                playery = 15
            if movetile == stdd:
                ignoreheldup = True
                cworld = "underworld"
                direction = "down"
                playerx = 10
                playery = 8
            if movetile == stud:
                ignorehelddown = True
                cworld = "overworld"
                direction = "up"
                playerx = 10
                playery = 6
            if movetile == stur:
                ignoreheldright = True
                cworld = "overworld"
                direction = "left"
                playerx = 15
                playery = 15

    if moving:  # Smooth map scrolling
        movetimer += 1
        if xoffset > 0:
            xoffset -= 6
        elif xoffset < 0:
            xoffset += 6
        elif yoffset > 0:
            yoffset -= 6
        elif yoffset < 0:
            yoffset += 6
        if xoffset == yoffset == 0:
            movetimer = 0
            moving = False
            lastbumped = (0,0)

    if dead and deadtimer == 2:
        handleNotif((0,0))
    
    if dead:
        deadtimer += 1

    if deadtimer > 12:
        while dead:
            keys.GetInput()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
        
        
            deadtimer += 1
            # print(deadtimer)
            if keys.esc != KS.NOTPRESSED:
                pygame.quit()
                sys.exit()           
            if deadtimer == 120:
                pygame.quit()
                sys.exit()
            clock.tick(framerate)

    if transition:
        transitiontimer += 1
        if transitiontimer == transitionduration:
            transition = False
            moving = False

    # if keys.debug9 != KS.NOTPRESSED:
    #     handleNotif(blank,5)


    # if keys.debug8 == KS.PRESSED:
    #     pygame.image.save(underworld_surface, "screenshot1.png")

    # if keys.debug7 == KS.PRESSED:
    #     pygame.image.save(overworld_surface, "screenshot2.png")

    # Blit last frame onto separate surface (for ghosting effect)
    lastscreen.blit(screen,(0,0))

    lastscreen.set_alpha(64)

    screen.fill(background_color)
    screen.blit(ui,(0,0))

    # Draw UI bars
    # if keys.debug2 == KS.PRESSED:
    #     playerhp -= 10

    # if keys.debug3 == KS.PRESSED:
    #     playerhp = playermaxhp

    # if keys.debug4 == KS.PRESSED:
    #     playerhp = 0

    # if keys.debug5 == KS.PRESSED:
    #     print(inventory)

    # if keys.debug6 == KS.PRESSED:
    #     print(str(playerattack) + " " + str(playerdefense))

    if displayhp > playerhp:
        displayhp -= (playermaxhp/27)
        if displayhp < playerhp:
            displayhp = playerhp
    elif displayhp < playerhp:
        displayhp += (playermaxhp/27)
        if displayhp > playerhp:
            displayhp = playerhp

    if displaymana > playermana:
        displaymana -= (playermaxmana/27)
        if displaymana < playermana:
            displaymana = playermana
    elif displaymana < playermana:
        displaymana += (playermaxmana/27)
        if displaymana > playermana:
            displaymana = playermana

    if displayenemyhp > enemyhp:
        displayenemyhp -= (enemymaxhp/27)
        if displayenemyhp < enemyhp:
            displayenemyhp = enemyhp
    elif displayenemyhp < enemyhp:
        displayenemyhp += (enemymaxhp/27)
        if displayenemyhp > enemyhp:
            displayenemyhp = enemyhp

    barshp = abs(int(displayhp/playermaxhp*27-27))
    if barshp>27:
        barshp = 27

    barsmana = abs(int(displaymana/playermaxmana*27-27))
    if barsmana>27:
        barsmana = 27

    if enemymaxhp == 0:
        barsenemy = 27
    else:
        barsenemy = abs(int(displayenemyhp/enemymaxhp*27-27))
    if barsenemy>27:
        barsenemy = 27

    while barshp != 0:
        screen.blit(bar_segment,(74*6,(12*6+barshp*6)))
        barshp-=1

    while barsmana != 0:
        screen.blit(bar_segment,(80*6,(12*6+barsmana*6)))
        barsmana-=1

    while barsenemy != 0:
        screen.blit(bar_segment,(68*6,(12*6+barsenemy*6)))
        barsenemy-=1

    # Change the direction Affection and Affliction are facing

    npcwdx = playerx - 20
    npcwdy = playery - 8
    if abs(npcwdx) == abs(npcwdy) and abs(npcwdx)  < 3:
        pass
        if direction=="left" and npcwdx < 0:
            overworld[8][20]=pwsl
        if direction=="right" and npcwdx > 0:
            overworld[8][20]=pwsr
        if direction=="up" and npcwdy < 0:
            overworld[8][20]=pwsu
        if direction=="down" and npcwdy > 0:
            overworld[8][20]=pwsd
    if abs(npcwdx) > abs(npcwdy):
        if npcwdx > 0:
            overworld[8][20]=pwsr
        else:
            overworld[8][20]=pwsl
    if abs(npcwdx) < abs(npcwdy):
        if npcwdy < 0:
            overworld[8][20]=pwsu
        else:
            overworld[8][20]=pwsd
    else:
        cplayersprite = blank

    npcsdx = playerx - 6
    npcsdy = playery - 10
    if abs(npcsdx) == abs(npcsdy) and abs(npcsdy)  < 3:
        pass
        if direction=="left" and npcsdx <0:
            overworld[10][6]=pssl
        if direction=="right" and npcsdx > 0:
            overworld[10][6]=pssr
        if direction=="up" and npcsdy < 0:
            overworld[10][6]=pssu
        if direction=="down" and npcsdy > 0:
            overworld[10][6]=pssd
    if abs(npcsdx) > abs(npcsdy):
        if npcsdx > 0:
            overworld[10][6]=pssr
        else:
            overworld[10][6]=pssl
    if abs(npcsdx) < abs(npcsdy):
        if npcsdy < 0:
            overworld[10][6]=pssu
        else:
            overworld[10][6]=pssd
    else:
        pass

    # Does the player have a potion? If so, use it
    if playerhp/playermaxhp < 0.25 or playermana/playermaxmana < 0.25:
        i = 1
        for i in range(10):
            if inventory[i] == potion:
                inventory[i] = blank
                playerhp = playermaxhp
                playermana = playermaxmana
                break

    # Draw inventory items

    screen.blit(spritesheet,(86*6,30*6),getCoords(inventory[0][0],inventory[0][1]))
    screen.blit(spritesheet,(66*6,43*6),getCoords(inventory[1][0],inventory[1][1]))
    screen.blit(spritesheet,(77*6,43*6),getCoords(inventory[2][0],inventory[2][1]))
    screen.blit(spritesheet,(88*6,43*6),getCoords(inventory[3][0],inventory[3][1]))
    screen.blit(spritesheet,(66*6,54*6),getCoords(inventory[4][0],inventory[4][1]))
    screen.blit(spritesheet,(77*6,54*6),getCoords(inventory[5][0],inventory[5][1]))
    screen.blit(spritesheet,(88*6,54*6),getCoords(inventory[6][0],inventory[6][1]))
    screen.blit(spritesheet,(66*6,65*6),getCoords(inventory[7][0],inventory[7][1]))
    screen.blit(spritesheet,(77*6,65*6),getCoords(inventory[8][0],inventory[8][1]))
    screen.blit(spritesheet,(88*6,65*6),getCoords(inventory[9][0],inventory[9][1]))

    # Set player sprite
    if vocation:
        if direction == "left":
            if movetimer in [1,2,3,6,7,8]:
                cplayersprite = pwwl
            else:
                cplayersprite = pwsl
        if direction == "right":
            if movetimer in [1,2,3,6,7,8]:
                cplayersprite = pwwr
            else:
                cplayersprite = pwsr
        if direction == "up":
            if movetimer in [1,2,3,6,7,8]:
                cplayersprite = pwwu
            else:
                cplayersprite = pwsu
        if direction == "down":
            if movetimer in [1,2,3,6,7,8]:
                cplayersprite = pwwd
            else:
                cplayersprite = pwsd
    else:
        if direction == "left":
            if movetimer in [1,2,3,6,7,8]:
                cplayersprite = pswl
            else:
                cplayersprite = pssl
        if direction == "right":
            if movetimer in [1,2,3,6,7,8]:
                cplayersprite = pswr
            else:
                cplayersprite = pssr
        if direction == "up":
            if movetimer in [1,2,3,6,7,8]:
                cplayersprite = pswu
            else:
                cplayersprite = pssu
        if direction == "down":
            if movetimer in [1,2,3,6,7,8]:
                cplayersprite = pswd
            else:
                cplayersprite = pssd
        
    # if keys.debug1 == KS.PRESSED:
    #     print("X:" + str(playerx) + " Y:" + str(playery) + " (" + cworld + ")")

    # Draw the game world, both of them
    overworld_surface.fill(background_color)
    underworld_surface.fill(background_color)
    for i in range(20):
        for j in range(26):
            overworld_surface.blit(spritesheet, (60*j, 60*i), getCoords(overworld[i][j][0],overworld[i][j][1]))
            underworld_surface.blit(spritesheet, (60*j, 60*i), getCoords(underworld[i][j][0],underworld[i][j][1]))

    if (framecounter-20)%40 == 0:
        #print("Player attacks")
        pass

    if (framecounter)%40 == 0:
        #print("Monster attacks")
        pass

    # Monster logic

    for monster in monsters:
        
        if monster.world == cworld and not monster.dead:
            monstersprite = pygame.Surface((60,60))
            monstersprite.fill(background_color)
            #monstersprite.fill((0,0,0))




            if ((monster.x == playerx and abs(playery-monster.y) == 1) or (monster.y == playery and abs(playerx-monster.x) == 1)) and (monster.xoffset == monster.yoffset == 0):

                combattimer = 120
                combat = True
                enemymaxhp = monster.maxhp

                if framecounter%40 == 0 and not moving and cworld == monster.world:
                
                    playerhp -= 20 - playerdefense
                    pdamageanim = monster.attackanim
                    pdamagetimer = 1
                    
                    snaptoenemy = True
                    enemyhp = monster.hp
                    enemymaxhp = monster.maxhp
                    
                    if monster.x - playerx == 1:
                        monster.csprite = monster.sl
                    if monster.x - playerx == -1:
                        monster.csprite = monster.sr
                    if monster.y - playery == 1:
                        monster.csprite = monster.su
                    if monster.y - playery == -1:
                        monster.csprite = monster.sd

            elif framecounter%40 == 0:

                validdir = False
                while not validdir:
                   
                    monsterdirection = random.randrange(4)
                    if monsterdirection == 0:
                        nextx = monster.x + 1
                        nexty = monster.y
                    if monsterdirection == 1:
                        nextx = monster.x - 1
                        nexty = monster.y
                    if monsterdirection == 2:
                        nexty = monster.y + 1
                        nextx = monster.x
                    if monsterdirection == 3:
                        nexty = monster.y - 1
                        nextx = monster.x
                    if cworld == "overworld":
                        if overworld[nexty][nextx]==gras and abs(nextx-monster.startx) < 3 and abs(nexty-monster.starty) < 3:
                            validdir = True
                    else:
                        if underworld[nexty][nextx]==gras and abs(nextx-monster.startx) < 3 and abs(nexty-monster.starty) < 3:
                            validdir = True

                if monsterdirection == 0:
                    monster.x += 1
                    monster.movetimer = 0
                    monster.xoffset = -60
                if monsterdirection == 1:
                    monster.x -= 1
                    monster.movetimer = 0
                    monster.xoffset =60
                if monsterdirection == 2:
                    monster.y += 1
                    monster.movetimer = 0
                    monster.yoffset = -60
                if monsterdirection == 3:
                    monster.y -= 1
                    monster.movetimer = 0
                    monster.yoffset = 60

            if monster.xoffset > 0:
                monster.xoffset -= 6
                if monster.movetimer in [1,2,3,6,7,8]:
                    monster.csprite = monster.wl
                else:
                    monster.csprite = monster.sl
                monster.movetimer += 1
            elif monster.xoffset < 0:
                monster.xoffset += 6
                if monster.movetimer in [1,2,3,6,7,8]:
                    monster.csprite = monster.wr
                else:
                    monster.csprite = monster.sr
                monster.movetimer += 1
            elif monster.yoffset > 0:
                monster.yoffset -= 6
                if monster.movetimer in [1,2,3,6,7,8]:
                    monster.csprite = monster.wu
                else:
                    monster.csprite = monster.su
                monster.movetimer += 1
            elif monster.yoffset < 0:
                monster.yoffset += 6
                if monster.movetimer in [1,2,3,6,7,8]:
                    monster.csprite = monster.wd
                else:
                    monster.csprite = monster.sd
                monster.movetimer += 1
            if monster.xoffset == monster.yoffset == 0:
                monster.movetimer = 0
                #monster.csprite = pwsd
                #monster.movetimer += 1

            # monstersprite.blit(spritesheet,(0,0),getCoords(monster.csprite[0],monster.csprite[1]))
            # overworld_surface.blit(monstersprite, (60*monster.x + monster.xoffset, 60*monster.y + monster.yoffset))

            if (monster.x == playerx and abs(playery-monster.y) == 1) or (monster.y == playery and abs(playerx-monster.x) == 1) and snaptoenemy:
                if movetimer == 0 and snaptoenemy:
                        enemyhp = monster.hp
                        if monster.x - playerx == 1:
                            cplayersprite = psr
                        if monster.x - playerx == -1:
                            cplayersprite = psl
                        if monster.y - playery == 1:
                            cplayersprite = psd
                        if monster.y - playery == -1:
                            cplayersprite = psu
                if framecounter%20 == 0 and framecounter%40 != 0 and inventory[0] != blank and moving == False and playermana > 0:

                    if inventory[0] in [wand,axe]:
                        monster.hp -= 30
                    elif inventory[0] == hammer:
                        monster.hp -= 20
                    elif inventory[0] == sword:
                        monster.hp -= 10

                    if vocation == False:
                        playermana -= 8
                        if playermana < 0:
                            playermana = 0
                    
                    if inventory[0] == wand:
                        edamageanim = attack1
                    elif inventory[0] == sword:
                        edamageanim = attack2
                    elif inventory[0] == hammer:
                        edamageanim = attack3
                    else:
                        edamageanim = attack4
                    monster.damagetimer = 1
                    monster.lastsprite = monster.csprite
                    enemyhp = monster.hp
                    if monster.hp <= 0:
                        monster.dead = True
                        if cworld == "overworld":
                            overworld[monster.y][monster.x] = monster.drop

                        else:
                            underworld[monster.y][monster.x] = monster.drop
                          
                        monster.x = 0
                        monster.y = 0
                        handleLevel(monster.xp)

            if monster.damagetimer > 0:
                monster.csprite = edamageanim[int(monster.damagetimer)-1]
                monster.damagetimer += 0.5
                if int(monster.damagetimer) > 3:
                    monster.damagetimer = 0
                    monster.csprite = monster.lastsprite

            monstersprite.blit(spritesheet,(0,0),getCoords(monster.csprite[0],monster.csprite[1]))
            if monster.world == "overworld":
                overworld_surface.blit(monstersprite, (60*monster.x + monster.xoffset, 60*monster.y + monster.yoffset))
            else:
                underworld_surface.blit(monstersprite, (60*monster.x + monster.xoffset, 60*monster.y + monster.yoffset))

    if combat:
        combattimer -= 1

    if not combat and framecounter%20 == 0 and framecounter%40 != 0:
        playerhp += (playermaxhp/10)
        playermana += (playermaxmana/10)
        if playerhp > playermaxhp:
            playerhp = playermaxhp
        if playermana > playermaxmana:
            playermana = playermaxmana


    # If player is being damaged, override the sprite
    if pdamagetimer > 0:
        cplayersprite = pdamageanim[int(pdamagetimer)-1]
        pdamagetimer += 0.5
        if int(pdamagetimer) > 3:
            pdamagetimer = 0

    # Render the current player sprite onto player surface
    player.fill(background_color)
    player.blit(spritesheet,(0,0),getCoords(cplayersprite[0],cplayersprite[1]))

    # Render the game map at correct offset
    if cworld == "overworld":
        world_render.blit(overworld_surface,(-1*(60*playerx)+60*2.6+xoffset,-1*(60*playery)+60*3+yoffset))
    else:
        world_render.blit(underworld_surface,(-1*(60*playerx)+60*2.6+xoffset,-1*(60*playery)+60*3+yoffset))

    #player.fill((0,0,0))    # DEBUG black player sprite
    world_render.blit(player,(60*2.6,60*3)) # Put the player on the screen, always at the center

    if transition:      # If player is on stairs, show black screen instead
        world_render.fill((0,0,0))

    screen.blit(world_render,(18,30))   # Display game map

    # Draw notifications
    if notiftimer != 0:
        notiftimer += 1
        tempnotif = pygame.Surface(notif.get_size())
        tempnotif.fill(background_color)
        tempnotif.blit(notif,(0,0))
        if notiftimer > 4:
            screen.blit(tempnotif,(int((62*6-tempnotif.get_width())/2+3)+18,31*6-tempnotif.get_height()))
        if notiftimer == notifduration:
            notiftimer = 0

    screen.blit(scanlines,(0,0))        # Add scanlines
    screen.blit(lastscreen,(0,0))       # Add ghosting
    framecounter+=1
    pygame.display.flip()
    clock.tick(20)