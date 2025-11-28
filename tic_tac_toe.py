import pygame
pygame.init()


screen = pygame.display.set_mode((600, 700))
pygame.display.set_caption("Tic Tac Toe Game - X O Game")


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (50, 150, 255)
GREEN = (50, 220, 120)
RED = (255, 80, 80)

font_big = pygame.font.Font(None, 120)
font_medium = pygame.font.Font(None, 60)
font_small = pygame.font.Font(None, 40)
font_brand = pygame.font.Font(None, 30)

# Game Variables
size = 200
board = [["", "", ""], ["", "", ""], ["", "", ""]]
player = "X"
winner = ""
game_over = False
show_start = True


#BRAND TEXT FUNCTION
def show_brand():
    brand = font_brand.render("Made by AdminXpert", True, (80, 80, 80))
    screen.blit(brand, (380, 660))   # bottom-right corner


def draw_board():
    screen.fill(WHITE)

    
    turn_text = font_small.render(f"Turn: {player}", True, BLUE)
    screen.blit(turn_text, (20, 610))

    
    pygame.draw.line(screen, BLACK, (200, 0), (200, 600), 5)
    pygame.draw.line(screen, BLACK, (400, 0), (400, 600), 5)
    pygame.draw.line(screen, BLACK, (0, 200), (600, 200), 5)
    pygame.draw.line(screen, BLACK, (0, 400), (600, 400), 5)

   
    for r in range(3):
        for c in range(3):
            if board[r][c] != "":
                color = RED if board[r][c] == "X" else BLUE
                text = font_big.render(board[r][c], True, color)
                screen.blit(text, (c * size + 55, r * size + 40))

    #Show branding
    show_brand()


def check_winner():
    global winner, game_over

    # Rows & Columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != "":
            winner = board[i][0]
            game_over = True
        if board[0][i] == board[1][i] == board[2][i] != "":
            winner = board[0][i]
            game_over = True

    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] != "":
        winner = board[0][0]
        game_over = True
    if board[0][2] == board[1][1] == board[2][0] != "":
        winner = board[0][2]
        game_over = True

    # Draw condition
    if not game_over:
        filled = all(board[r][c] != "" for r in range(3) for c in range(3))
        if filled:
            winner = "Draw"
            game_over = True


def show_winner_screen():
    screen.fill(WHITE)

    if winner == "Draw":
        msg = "Game Draw!"
        color = BLACK
    else:
        msg = f"{winner} Wins!"
        color = GREEN

    text = font_medium.render(msg, True, color)
    screen.blit(text, (200, 260))

    # Restart button
    pygame.draw.rect(screen, BLUE, (200, 350, 200, 80), border_radius=12)
    restart_text = font_small.render("Restart", True, WHITE)
    screen.blit(restart_text, (255, 375))

    #Show branding
    show_brand()


def start_screen():
    screen.fill(WHITE)

    title = font_medium.render("Tic Tac Toe", True, BLUE)
    screen.blit(title, (200, 200))

    pygame.draw.rect(screen, GREEN, (200, 300, 200, 80), border_radius=12)
    play_text = font_small.render("Play Game", True, WHITE)
    screen.blit(play_text, (235, 325))

    #Show branding
    show_brand()


def reset_game():
    global board, player, winner, game_over, show_start
    board = [["", "", ""], ["", "", ""], ["", "", ""]]
    player = "X"
    winner = ""
    game_over = False
    show_start = False


# Main loop
run = True
while run:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        # Start screen click
        if show_start and event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            if 200 <= mx <= 400 and 300 <= my <= 380:
                show_start = False

        # Game click
        if not show_start and not game_over and event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()

            if my < 600:
                r = my // 200
                c = mx // 200

                if board[r][c] == "":
                    board[r][c] = player
                    player = "O" if player == "X" else "X"
                    check_winner()

        # Restart button click
        if game_over and event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            if 200 <= mx <= 400 and 350 <= my <= 430:
                reset_game()

    
    if show_start:
        start_screen()
    elif game_over:
        show_winner_screen()
    else:
        draw_board()

    pygame.display.update()

pygame.quit()
