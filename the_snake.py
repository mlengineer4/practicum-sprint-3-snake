from random import choice

import pygame

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 20

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()
CENTER = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
ARROWS = {pygame.K_UP: UP, pygame.K_DOWN: DOWN,
          pygame.K_LEFT: LEFT, pygame.K_RIGHT: RIGHT}


class GameObject:
    """Объект на клетчатом поле."""

    def __init__(self, body_color=None):
        self.body_color = body_color
        self.position = CENTER

    def draw_cell(self, position):
        """Закрашивает клетку и обводит её границу."""
        rect = pygame.Rect(position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

    def draw(self):
        """Задаёт общий интерфейс отрисовки."""


class Apple(GameObject):
    """Яблоко на свободной клетке."""

    def __init__(self, occupied=()):
        super().__init__(APPLE_COLOR)
        self.randomize_position(occupied)

    def randomize_position(self, occupied=()):
        """Выбирает случайную клетку вне змейки."""
        taken = set(occupied)
        free = [(x, y) for x in range(0, SCREEN_WIDTH, GRID_SIZE)
                for y in range(0, SCREEN_HEIGHT, GRID_SIZE)
                if (x, y) not in taken]
        self.position = choice(free)

    def draw(self):
        """Показывает яблоко."""
        self.draw_cell(self.position)


class Snake(GameObject):
    """Змейка хранит координаты от головы до хвоста."""

    def __init__(self):
        super().__init__(SNAKE_COLOR)
        self.reset()
        self.direction = RIGHT

    def reset(self):
        """Начинает новый раунд."""
        self.length = 1
        self.position = CENTER
        self.positions = [CENTER]
        self.direction = choice((UP, DOWN, LEFT, RIGHT))
        self.next_direction = None
        self.last = None

    def get_head_position(self):
        """Возвращает координаты головы."""
        return self.positions[0]

    def update_direction(self):
        """Применяет поворот перед шагом."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Передвигает голову с переходом через край поля."""
        x, y = self.get_head_position()
        dx, dy = self.direction
        self.position = ((x + dx * GRID_SIZE) % SCREEN_WIDTH,
                         (y + dy * GRID_SIZE) % SCREEN_HEIGHT)
        self.positions.insert(0, self.position)
        self.last = None
        if len(self.positions) > self.length:
            self.last = self.positions.pop()

    def draw(self):
        """Рисует все звенья."""
        for position in self.positions:
            self.draw_cell(position)


def handle_keys(game_object):
    """Обрабатывает стрелки и закрытие окна."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN and event.key in ARROWS:
            dx, dy = game_object.direction
            turn = ARROWS[event.key]
            if turn != (-dx, -dy):
                game_object.next_direction = turn


def main():
    """Запускает игровой цикл."""
    pygame.init()
    snake = Snake()
    apple = Apple(snake.positions)
    while True:
        clock.tick(SPEED)
        handle_keys(snake)
        snake.update_direction()
        snake.move()
        head = snake.get_head_position()
        if head in snake.positions[1:]:
            snake.reset()
            apple.randomize_position(snake.positions)
        elif head == apple.position:
            snake.length += 1
            snake.positions.append(snake.last)
            snake.last = None
            if snake.length == GRID_WIDTH * GRID_HEIGHT:
                snake.reset()
            apple.randomize_position(snake.positions)
        screen.fill(BOARD_BACKGROUND_COLOR)
        apple.draw()
        snake.draw()
        pygame.display.update()


if __name__ == '__main__':
    main()
