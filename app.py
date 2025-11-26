#Import 
import pygame
import Algo as algo
import numpy as np
from random import randint
import numpy.random as rd
import math

#Init variable
def game():
    menu_algo, menu_size = menu()

    pygame.init()
    screen = pygame.display.set_mode((700, 700))
    running = True
    points = algo.init_map(menu_size)
    algo.print_map(points, menu_size)

    width, height = screen.get_size()
    scale = int(width * 0.8)   # occupe 80% de la fenêtre
    offset = int(width * 0.1)  # marge de 10%


    if(menu_algo == "PPP"):
        sommet_init = 1
        cycle = algo.PPP(points,sommet_init)
        copy_cycle = cycle.copy()
        opt_cycle = algo.OptPPP(cycle)

    algo.print_cycle(cycle)
    cpt = 1
    font = pygame.font.Font(None, 36)
    center = pygame.math.Vector2(300, 200)

    #Initialisation d'un tableau aléatoire de couleurs
    color = []
    for i in range(len(cycle)):
        color.append((rd.randint(0,255), rd.randint(0,255), rd.randint(0,255)))

    #Text Area
    base_font = pygame.font.Font(None, 32)
    user_text = ''

    input_rect = pygame.Rect(360, 10, 140, 32)
    color_passive = pygame.Color('lightskyblue3')
    color_active = pygame.Color('dodgerblue2')
    active = False



    #Case pour choisir d'optimiser ou non 
    rect_opti = pygame.Rect(670, 10, 20, 20)
    optimisation_active = False
    text_opti = 'Optimisation PPP : '


    #Text choisir sommet initial
    init_sommet_text = 'Choisir sommet initial (1-'+ str(len(points)) +') :'
    init_sommet_rect = pygame.Rect(10, 10, 140, 32)


    #Game loop
    while running:

        #Event loop
        for event in pygame.event.get():
            #Gestion de la fermeture de la fenêtre
            if event.type == pygame.QUIT:
                running = False

            #Gestion des événements souris et clavier
            #Souris : 
            if event.type == pygame.MOUSEBUTTONDOWN:

                #Clic sur la case Optimisation PPP
                if rect_opti.collidepoint(event.pos):
                    optimisation_active = not optimisation_active
                    if optimisation_active:
                        opt_cycle = algo.OptPPP(cycle.copy())

                #Clic sur la Text Area choix du sommet initial
                if input_rect.collidepoint(event.pos):
                    active = not active
                else:
                    active = False

            #Clavier :
            if event.type == pygame.KEYDOWN and active:
                
                #Appuyer sur Entrée pour valider le sommet initial
                if event.key == pygame.K_RETURN:
                    #Si le sommet et correct, on relance l'algorithme PPP avec le nouveau sommet initial et on remet le texte à vide
                    if user_text != '':
                        if(int(user_text) >1 and int(user_text) < len(points)):
                            sommet_init = int(user_text)
                            print("Sommet initial choisi : ", sommet_init)
                            copy_cycle = algo.PPP(points,sommet_init)
                            algo.print_cycle(cycle)
                        user_text = ''
                #Gestion de la touche backspace pour effacer le dernier caractères
                if event.key == pygame.K_BACKSPACE:
                    user_text = user_text[0:-1]
                else:
                    #Ajouter le caractère tapé dans la Text Area si c'est un chiffre
                    if event.unicode.isdigit():
                        user_text += event.unicode
                
                
        screen.fill((255, 255, 255))

        
        #Initialisation des variable 
        
        

        cycle = opt_cycle if optimisation_active else copy_cycle


        #Affichage des points au coordonnées générées et du cycle
        draw_points(screen, points, scale , offset, color, cycle, font)
    
        #Texte choisir sommet initial
        init_sommet_surface = base_font.render(init_sommet_text, True, (0,0,0))
        screen.blit(init_sommet_surface, (init_sommet_rect.x, init_sommet_rect.y))
       

       #Text Area
        if active:
            color_rect = color_active
        else:
            color_rect = color_passive
        pygame.draw.rect(screen, color_rect, input_rect, 2 )

        text_surface = base_font.render(user_text, True, (0, 0, 0))
        screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5))

        input_rect.w = max(100, text_surface.get_width() + 10)

        #Affichage case optimisation PPP
        text_opti_surface = base_font.render(text_opti, True, (0,0,0))
        screen.blit(text_opti_surface, (rect_opti.x - 160, rect_opti.y + 5))
        pygame.draw.rect(screen, (0,0,0), rect_opti, 2)
    
        #Affichage à l'écran
        pygame.display.flip() 
    pygame.quit()



#Fonction pour dessiner les points 
def draw_points(screen, points, scale, offset, color, cycle, font):
    cpt = 1
    cptColor = 0
    for px, py in points:
            if (px,py) == cycle[0]:
                pygame.draw.circle(screen, (0, 255, 0), (int(px * scale + offset), int(py * scale + offset)), 15)
            #Affichage des points
            x = int(px * scale + offset)
            y = int(py * scale + offset)
            pygame.draw.circle(screen, (255, 0, 0), (x, y), 13)

            #Affichage des numéros
            text = font.render(str(cpt), True, (0, 0, 0))
            text_rect = text.get_rect(center=(x, y))
            screen.blit(text, text_rect)

            cpt +=1

            xC = int(px * scale + offset)
            yC = int(py * scale + offset)

            pxN, pyN = cycle[(cycle.index((px,py)) + 1) % len(cycle)]
            xN = int(pxN * scale + offset)
            yN = int(pyN * scale + offset)

            # Ligne du cycle
            pygame.draw.line(screen, color[cptColor], (xC, yC), (xN, yN), 5)
            cptColor += 1

            
            # --- FLÈCHE ORIENTÉE ---
            # milieu du segment
            mid_x = (xC + xN) // 2
            mid_y = (yC + yN) // 2

            # vecteur direction
            dx = xN - xC
            dy = yN - yC

            # angle du segment
            angle = math.atan2(dy, dx)

            # taille de la flèche
            size = 10

            # points de la flèche (triangle)
            arrow = [
                (mid_x + size * math.cos(angle),
                mid_y + size * math.sin(angle)),

                (mid_x + size * math.cos(angle + 2.5),
                mid_y + size * math.sin(angle + 2.5)),

                (mid_x + size * math.cos(angle - 2.5),
                mid_y + size * math.sin(angle - 2.5))
            ]

            pygame.draw.polygon(screen, (0,0,0), arrow)
#Affichage du menu 
def menu():
    pygame.init()
    screen = pygame.display.set_mode((500, 500))
    font = pygame.font.Font(None, 40)
    running = True

    # Paramètres par défaut
    algo_selected = "PPP"
    nb_sommets = 10

    while running:
        screen.fill((255, 255, 255))

        # Afficher instructions
        screen.blit(font.render("Choisir l'algo :", True, (0,0,0)), (50,50))
        screen.blit(font.render("PPP", True, (0,0,0)), (70,100))
        screen.blit(font.render("Autre", True, (0,0,0)), (70,150))

        screen.blit(font.render(f"Nb sommets : {nb_sommets}", True, (0,0,0)), (50, 250))
        screen.blit(font.render("Appuyer sur + / - pour changer", True, (0,0,0)), (50, 300))

        # Bouton pour lancer
        pygame.draw.rect(screen, (0,0,0), (50,400,200,50))
        screen.blit(font.render("Lancer", True, (255,255,255)), (80,410))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return None, None

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_PLUS or event.key == pygame.K_KP_PLUS:
                    nb_sommets += 1
                if event.key == pygame.K_MINUS or event.key == pygame.K_KP_MINUS:
                    nb_sommets = max(1, nb_sommets - 1)
                if event.key == pygame.K_RETURN:
                    running = False


            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                # Vérifier si le bouton "Lancer" est cliqué
                if 50 <= mouse_pos[0] <= 250 and 400 <= mouse_pos[1] <= 450:
                    running = False

    return algo_selected, nb_sommets

#Lancer le jeu
game()