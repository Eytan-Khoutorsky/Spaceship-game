##########################################
# Importation des modules
import os
os.environ['SDL_VIDEO_WINDOW_POS'] = "%d,%d" % (50,5) # Pour change le positionnement initial de la fenêtre
import pgzrun
# pyright: reportUndefinedVariable=false

##########################################              
# Définitions des constantes globales
LONGUEUR_BALLE = 16
LARGEUR_BALLE = 8
WIDTH = 1200
HEIGHT = 650
COULEUR_SEPARATION = (255,255,255)
LARGEUR_SEPARATION = 20
SPACESHIP_SPEED = 10
COULEUR_BALLE = "yellow"
BALLE_SPEED = 12
MAX_BALLES = 5
MAX_SCORE = 10
##########################################
# Définition des variables globales
SCORE_GREEN = 0
SCORE_PINK = 0
GAME_OVER = False
##########################################
# Définition des listes et autres structures de données
balles_vert = []
balles_pink = []
##########################################
# Création et positionnement initial  des sprites

green = Actor("green")
green.center = (200,HEIGHT/2)

pink = Actor("pink")
pink.center = (WIDTH-200,HEIGHT/2)
##########################################
# Créations des éléments visuels (formes)

separation = Rect(WIDTH/2-LARGEUR_SEPARATION/2,0,LARGEUR_SEPARATION,HEIGHT)

##########################################
##########################################
# Définitions des fonctions
def reset():
    global SCORE_GREEN,SCORE_PINK,GAME_OVER

    SCORE_GREEN = 0
    SCORE_PINK = 0
    GAME_OVER = False
    green.center = (200,HEIGHT/2)
    pink.center = (WIDTH-200, HEIGHT/2)


def control_green():
    if GAME_OVER == False:

        if keyboard.d and green.right< separation.left:
            green.x = green.x+SPACESHIP_SPEED
        if keyboard.a and green.left > 0:
            green.x = green.x-SPACESHIP_SPEED
        if keyboard.s and green.bottom<HEIGHT:
            green.y = green.y+SPACESHIP_SPEED
        if keyboard.w and green.top>0:
            green.y = green.y-SPACESHIP_SPEED


def control_pink():
    if GAME_OVER == False:
        if keyboard.right and pink.right<WIDTH:
            pink.x = pink.x+SPACESHIP_SPEED
        if keyboard.left and pink.left>separation.right:
            pink.x = pink.x-SPACESHIP_SPEED
        if keyboard.down and pink.bottom<HEIGHT:
            pink.y = pink.y+SPACESHIP_SPEED
        if keyboard.up and pink.top>0:
            pink.y = pink.y-SPACESHIP_SPEED

def on_key_down(key):
    if GAME_OVER == False:
        if key == keys.SPACE and len(balles_vert)<MAX_BALLES:

            balle = Rect(green.right,green.y, LONGUEUR_BALLE,LARGEUR_BALLE)
            balles_vert.append(balle)
        if key == keys.RSHIFT and len(balles_pink)<MAX_BALLES:
            balle = Rect(pink.left,pink.y,LONGUEUR_BALLE,LARGEUR_BALLE)
            balles_pink.append(balle)

def show_winner(joueur):
    screen.draw.text(joueur + " WINS",center = (WIDTH/2,HEIGHT/2),fontsize=200,)
    clock.schedule_unique(reset,4)

 

##########################################
# Affichage des éléments à l'écran 

def draw():
    global GAME_OVER,balles_pink,balles_vert
    #Dessin du fond d'ecran
    
    if GAME_OVER==False:
        screen.blit("bg_2",(0,0))
        #Ligne de separation
        screen.draw.filled_rect(separation,(COULEUR_SEPARATION))

        #Dessin des vaisseaux
        green.draw()
        pink.draw()
        for balle in balles_vert:
            screen.draw.filled_rect(balle,COULEUR_BALLE)
        for balle in balles_pink:
            screen.draw.filled_rect(balle,COULEUR_BALLE)

        #affichage du score
        screen.draw.text(str(SCORE_GREEN),topleft=(50,30),fontsize=70)
        screen.draw.text(str(SCORE_PINK),topright=(WIDTH-50,30),fontsize=70)

        #affichage du gagnant
        if SCORE_GREEN>=MAX_SCORE:
            GAME_OVER = True
            balles_vert=[]
            balles_pink=[]
            show_winner("GREEN")

        if SCORE_PINK>=MAX_SCORE:
            GAME_OVER = True
            balles_vert=[]
            balles_pink=[]
            show_winner("PINK")

##########################################
# Gestion des évènements (contrôle, déplacement, logique du jeu)

def update():
    global SCORE_GREEN
    global SCORE_PINK
        #Deplacement des vaisseaux
    control_green()
    control_pink()

        #gestion des balles
    for balle in balles_vert:
        balle.x +=  BALLE_SPEED
        if balle.x> WIDTH + 50:
            balles_vert.remove(balle)
    for balle in balles_pink:
        balle.x -=  BALLE_SPEED
        if balle.x<-50:
            balles_pink.remove(balle)
    #gestion des collisions
    for balle in balles_vert:
        if pink.colliderect(balle): # collision entre deux objets rectangles(balle et pink)
            SCORE_GREEN+=1
            balles_vert.remove(balle)
    for balle in balles_pink:
        if green.colliderect(balle):
            SCORE_PINK+=1
            balles_pink.remove(balle)



##########################################
# Activation de la fenêtre
# (Appel des fonctions update() et draw() en continu)
pgzrun.go()
