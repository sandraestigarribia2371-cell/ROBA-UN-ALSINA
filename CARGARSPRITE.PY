import pygame
import time






# 1. Inicializar Pygame
pygame.init()




# 2. Configurar la pantalla
fuente = pygame.font.Font(None, 36)
ancho_pantalla = 700
alto_pantalla = 600
pantalla = pygame.display.set_mode((ancho_pantalla, alto_pantalla))
pygame.display.set_caption("Mi primer juego con Pygame")




# 3. Cargar el sprite
# Asegúrate de que 'heroe.png' esté en la misma carpeta que tu script.
try:
    heroe_imagen = pygame.image.load("Heroe.png")
    enemy_imagen = pygame.image.load("enemigo.png")
    npc_imagen = pygame.image.load("npc.png")
    fondodepasto = pygame.image.load("pasto.jpg")
except pygame.error as e:
    print(f"Error al cargar la imagen: {e}")
    pygame.quit()
    exit()




# 4. Obtener el rectángulo de la imagen para posicionarla
heroe_rect = heroe_imagen.get_rect()
heroe_rect.center = (ancho_pantalla // 2, alto_pantalla // 2)
enemy_rect = enemy_imagen.get_rect()
enemy_rect.center = (ancho_pantalla // 4, alto_pantalla // 2)
npc_rect = npc_imagen.get_rect()
npc_rect.center = (ancho_pantalla // 2 + ancho_pantalla // 4, alto_pantalla // 2)




#definir velocidad del personaje
velocidad = 3
velocidad_enemigo = 1
entero_velocidad_enemigo = int(velocidad_enemigo)
nivel = entero_velocidad_enemigo




# 5. Bucle principal del juego
corriendo = True
while corriendo:
    entero_velocidad_enemigo = int(velocidad_enemigo)




    if nivel == 10:
        corriendo = False
    nivel = entero_velocidad_enemigo
    # Manejar eventos (cerrar la ventana)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False
    teclas = pygame.key.get_pressed()




    #movimiento del personaje principal
    if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
        heroe_rect.x -= velocidad
        velocidad_enemigo += 0.0009
    if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
        heroe_rect.x += velocidad
        velocidad_enemigo += 0.0009
    if teclas[pygame.K_UP] or teclas[pygame.K_w]:
        heroe_rect.y -= velocidad
        velocidad_enemigo += 0.0009
    if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
        heroe_rect.y += velocidad
        velocidad_enemigo += 0.0009




    #Si el jugador toca al enemigo, pierde
    if enemy_rect == heroe_rect:
        corriendo = False
    nivel = entero_velocidad_enemigo
   
    #movimiento del enemigo
    if heroe_rect.x > enemy_rect.x:
        time.sleep(0.02)
        enemy_rect.x += entero_velocidad_enemigo
        velocidad_enemigo += 0.0009
    if heroe_rect.x < enemy_rect.x:
        time.sleep(0.02)
        enemy_rect.x -= entero_velocidad_enemigo
        velocidad_enemigo += 0.0009
    if heroe_rect.y > enemy_rect.y:
        time.sleep(0.02)
        enemy_rect.y += entero_velocidad_enemigo
        velocidad_enemigo += 0.0009
    if heroe_rect.y < enemy_rect.y:
        time.sleep(0.02)
        enemy_rect.y -= entero_velocidad_enemigo
        velocidad_enemigo += 0.0009




    #límites del mapa
    if heroe_rect.x + 32 > ancho_pantalla:
        heroe_rect.x = ancho_pantalla - 32
    if heroe_rect.x <= 0:
        heroe_rect.x = 0
    if heroe_rect.y + 32 > alto_pantalla:
        heroe_rect.y = alto_pantalla - 32
    if heroe_rect.y <= 0:
        heroe_rect.y = 0




    if entero_velocidad_enemigo == velocidad:
        velocidad += 1




    # 6. Dibujar en la pantalla
    #17.9. Dibujar el relleno de la pantalla con la imagen del pasto
    ancho_pasto, alto_pasto = fondodepasto.get_size()
    for x in range(0, ancho_pantalla, ancho_pasto):
        for y in range(0, alto_pantalla, alto_pasto):
            pantalla.blit(fondodepasto, (x, y))


    # Dibujar el sprite en su posición
    pantalla.blit(heroe_imagen, heroe_rect)
    pantalla.blit(enemy_imagen, enemy_rect)
    pantalla.blit(npc_imagen, npc_rect)




    # 7. Actualizar la pantalla
    pygame.display.flip()




# 8. Salir de Pygame
if nivel == 10:
    time.sleep(2)
pygame.quit()
print("Game Over")
print("Nivel", nivel)
if nivel == 10:
    print("¡¡¡Ganaste!!!")


