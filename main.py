# import pygame
# import sys
# from pathlib import Path
#
# # ====================== КОНСТАНТЫ ======================
# SCREEN_WIDTH = 1280
# SCREEN_HEIGHT = 720
# FPS = 60
# TITLE = "Моя Крутая Игра"
#
# # ====================== ИНИЦИАЛИЗАЦИЯ ======================
# pygame.init()
# screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
# pygame.display.set_caption(TITLE)
# clock = pygame.time.Clock()
#
# # ====================== ОСНОВНОЙ ЦИКЛ ======================
# def main():
#     running = True
#
#     while running:
#         # --- Обработка событий ---
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 running = False
#
#         # --- Обновление игры ---
#         # Здесь будет вся логика
#
#         # --- Отрисовка ---
#         screen.fill((30, 30, 40))  # тёмно-синий фон
#
#         # Здесь рисуем всё, что нужно
#
#         pygame.display.flip()
#         clock.tick(FPS)
#
#     pygame.quit()
#     sys.exit()
#
#
# if __name__ == "__main__":
#     main()