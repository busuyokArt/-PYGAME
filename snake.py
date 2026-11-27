import random
import pygame

pygame.init()
W, H = 600, 400
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Змейка")
clock = pygame.time.Clock()

SIZE = 20
snake = [(100, 100), (80, 100), (60, 100)]
dx, dy = SIZE, 0  # Старт: движение направо
food = (300, 200)

run = True
while run:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      run = False
    elif event.type == pygame.KEYDOWN:
      # Вверх (стрелка вверх или W)
      if event.key in (pygame.K_UP, pygame.K_w) and dy != SIZE:
        dx, dy = 0, -SIZE
      # Вниз (стрелка вниз или S)
      elif event.key in (pygame.K_DOWN, pygame.K_s) and dy != -SIZE:
        dx, dy = 0, SIZE
      # Влево (стрелка влево или A)
      elif event.key in (pygame.K_LEFT, pygame.K_a) and dx != SIZE:
        dx, dy = -SIZE, 0
      # Вправо (стрелка вправо или D)
      elif event.key in (pygame.K_RIGHT, pygame.K_d) and dx != -SIZE:
        dx, dy = SIZE, 0
#движение
  hx, hy = next(iter(snake))
  head = (hx + dx, hy + dy)
  snake.insert(0, head)
#еда и рост
  if head == food:
    food = (random.randrange(0, W, SIZE), random.randrange(0, H, SIZE))
  else:
    snake.pop()
#пройгрыш
  nhx, nhy = head
  if nhx < 0 or nhx >= W or nhy < 0 or nhy >= H:
    run = False
  if head in snake[1:]:
    run = False
#отрисовка кадра
  screen.fill((0, 0, 0))
  fx, fy = food
  pygame.draw.rect(screen, (255, 0, 0), (fx, fy, SIZE, SIZE))
  for px, py in snake:
    pygame.draw.rect(screen, (0, 255, 0), (px, py, SIZE, SIZE))

  pygame.display.flip()
  clock.tick(10)

pygame.quit()
