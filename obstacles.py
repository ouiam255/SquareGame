import pygame, sys, random

# Initialisation
pygame.init()
LARGEUR, HAUTEUR = 600, 400
ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Évite les obstacles")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# Joueur
joueur = pygame.Rect(LARGEUR//2 - 25, HAUTEUR - 50, 50, 50)
vitesse_joueur = 6

# Obstacles
obstacles = []
vitesse_obstacles = 3
compteur_spawn = 0

# Score
score = 0
start_ticks = pygame.time.get_ticks()

# Boucle de jeu
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Contrôles
    touches = pygame.key.get_pressed()
    if touches[pygame.K_LEFT] and joueur.left > 0:
        joueur.x -= vitesse_joueur
    if touches[pygame.K_RIGHT] and joueur.right < LARGEUR:
        joueur.x += vitesse_joueur

    # Créer des obstacles
    compteur_spawn += 1
    if compteur_spawn > 30:  # toutes les ~0.5s
        compteur_spawn = 0
        x = random.randint(0, LARGEUR - 40)
        obstacles.append(pygame.Rect(x, -40, 40, 40))

    # Bouger les obstacles
    for obs in obstacles:
        obs.y += vitesse_obstacles

    # Supprimer ceux hors écran
    obstacles = [o for o in obstacles if o.y < HAUTEUR]

    # Collision
    for obs in obstacles:
        if joueur.colliderect(obs):
            pygame.quit()
            print(f"💀 Game Over — Score : {score}")
            sys.exit()

    # Score
    secondes = (pygame.time.get_ticks() - start_ticks) // 1000
    score = secondes

    # Augmenter la difficulté
    vitesse_obstacles = 3 + secondes // 5

    # Affichage
    ecran.fill((0, 0, 0))
    pygame.draw.rect(ecran, (0, 200, 0), joueur)
    for obs in obstacles:
        pygame.draw.rect(ecran, (200, 0, 0), obs)
    texte = font.render(f"Score : {score}", True, (255, 255, 255))
    ecran.blit(texte, (10, 10))
    pygame.display.flip()
    clock.tick(60)
