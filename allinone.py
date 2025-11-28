
import os
import subprocess as sp
import webbrowser
import pywhatkit
import speech_recognition as sr
import pyttsx3 as pts
import smtplib
import ssl
from email.message import EmailMessage
import streamlit as st
import pygame


selectbox = st.sidebar.selectbox(
    "Navigater : ",
    [
        "Home Page",
        "Calculator",
        "Conversions",
        "Palindrome Number",
        "ATM Machine",
        "Leap/Normal Year",
        "Number check",
        "Movie Ticket",
        "Email",
        "Open webpage",
        "Audio to text",
        "Text to audio",
        "Whatsapp Message",
        "Game"
    ],
)

def calculator():
    st.title("Calculator")
    operation = st.selectbox("Choose the operation", ["Addition", "Subtraction", "Multiplication", "Division"])
    n1 = st.number_input("Enter the number 1", value=0.0)
    n2 = st.number_input("Enter the number 2", value=0.0)

    if operation == "Addition":
        st.write("Result:", n1 + n2)
    elif operation == "Subtraction":
        st.write("Result:", n1 - n2)
    elif operation == "Multiplication":
        st.write("Result:", n1 * n2)
    else: 
        if n2 == 0:
            st.error("Cannot divide by zero")
        else:
            st.write("Result:", n1 / n2)

def check_num():
    st.title("Number check")
    number = st.number_input("Enter the number", value=0.0)
    if number > 0:
        st.success("Positive number")
    elif number < 0:
        st.success("Negative number")
    else:
        st.success("The number is 0")


def check_year():
    st.title("Year Check")
    year = st.number_input("Enter the year", value=2024, step=1)
    try:
        year_int = int(year)
        if (year_int % 400 == 0) or (year_int % 4 == 0 and year_int % 100 != 0):
            st.success(f"{year_int} is a leap year")
        else:
            st.success(f"{year_int} is a normal year")
    except Exception:
        st.error("Enter a valid year")


def movie_ticket():
    st.title("Movie ticket check")
    age = st.number_input("Enter your age:", min_value=0, value=18, step=1)
    ticket = st.selectbox("Do you have the ticket :", ["Yes", "No"])
    age = int(age)
    if age > 18:
        st.write("Checking your ticket...")
        if ticket == "No":
            st.write("You can't watch the movie")
        else:
            st.write("You can watch the movie")
    elif age < 15:
        st.write("You can watch the movie with parents")
    else:
        st.write("Not allowed")


def atm():
    st.title("ATM Machine")
    balance = 5000.0
    pin = "1234"
    user_pin = st.text_input("Enter your pin")
    if user_pin:
        if user_pin == pin:
            choice = st.selectbox("Choose", ["Withdraw", "Add money"])
            if choice == "Withdraw":
                st.write("Current balance:", balance)
                amount = st.number_input("Enter the amount to withdraw", min_value=0.0, value=0.0)
                if amount <= balance and amount > 0:
                    balance -= amount
                    st.success(f"Amount withdrawn: {amount}")
                    st.success(f"Current balance: {balance}")
                else:
                    st.error("Invalid input or insufficient balance")
            else:
                st.write("Current balance:", balance)
                amount = st.number_input("Enter the amount to add", min_value=0.0, value=0.0)
                if amount > 0:
                    balance += amount
                    st.success(f"Amount added: {amount}")
                    st.success(f"Current balance: {balance}")
        else:
            st.error("Wrong pin entered")


def conversion():
    st.title("Conversions Page")
    con_selectbox = st.selectbox(
        "Enter the type of conversion you want to do : ",
        ["Hours to minutes", "Km/hr to m/s", "Fahrenheit to Celsius", "Inches to Centimeter", "Kgs to pounds"],
    )
    data = st.number_input("Enter the value you want to convert :", value=0.0)

    if con_selectbox == "Hours to minutes":
        minutes = float(data) * 60
        st.write(f"The value in minutes is: {minutes} minutes")
    elif con_selectbox == "Km/hr to m/s":
        mps = float(data) * (5.0 / 18.0)
        st.write(f"The value in meter per second is: {mps} m/s")
    elif con_selectbox == "Fahrenheit to Celsius":
        c = (float(data) - 32.0) * (5.0 / 9.0)
        st.write(f"The value in Celsius is: {c} °C")
    elif con_selectbox == "Inches to Centimeter":
        cm = float(data) * 2.54
        st.write(f"The value in centimeter is: {cm} cm")
    else: 
        lbs = float(data) * 2.2046226218
        st.write(f"The value in pound is: {lbs} lbs")

def palindrome():
    st.title("Palindrome Number check")
    number = st.text_input("Enter the value :")
    if st.button("Check"):
        if number.strip().lstrip('-').isdigit():
            n = number.strip()
            if n.startswith('-'):
                n_check = n[1:]
            else:
                n_check = n
            if n_check == n_check[::-1]:
                st.success("The number is palindrome")
            else:
                st.error("Not a palindrome")
        else:
            st.error("Please enter a valid integer")


def email_msg():
    st.title("Send Email")
    email_to = st.text_input("Enter the email to receive the mail :")
    subject = st.text_input("Enter the Subject of the email")
    message = st.text_area("Enter the message you want to send ")
    if st.button("Send Email"):
        email1 = "your_email_id"  
        app_password = "app_psd"  
        if not email_to or not subject or not message:
            st.error("Fill all fields")
            return
        msg = EmailMessage()
        msg["From"] = email1
        msg["To"] = email_to
        msg["Subject"] = subject
        msg.set_content(message)
        context = ssl.create_default_context()
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
                server.login(email1, app_password)
                server.send_message(msg)
            st.success("Mail sent")
        except Exception as e:
            st.error(f"Failed to send mail: {e}")

def game_external():
    import pygame
    import random
    import time
    pygame.init()

    screen = pygame.display.set_mode((600, 700))
    pygame.display.set_caption("XO Game - Powered by AdminXpert")

    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    size = 200

    # SIMPLE BUILT-IN SOUNDS (NO FILES NEEDED)
    def play_click():
        snd = pygame.mixer.Sound(buffer=b'\x00' * 800)  # small beep
        snd.play()

    def play_win():
        snd = pygame.mixer.Sound(buffer=b'\x00' * 3000)  # longer beep
        snd.play()

    board = [["", "", ""],
             ["", "", ""],
             ["", "", ""]]

    player = "x"
    human = "x"
    ai = "o"

    font = pygame.font.Font(None, 100)
    msg_font = pygame.font.Font(None, 60)
    small_font = pygame.font.Font(None, 40)

    run = True
    game_over = False
    winner = None
    show_choice = False

    x_score = 0
    o_score = 0
    win_line = []

    # Animation for drawing X/O
    def animate_piece(text, x, y):
        for i in range(1, 25):
            anim = font.render(text, True, (i * 10, i * 5, i * 8))
            screen.blit(anim, (x, y))
            pygame.display.update()
            pygame.time.delay(10)

    # Reset board
    def reset_game():
        nonlocal board, player, game_over, winner, show_choice, win_line
        board = [["", "", ""], ["", "", ""], ["", "", ""]]
        player = "x"
        game_over = False
        winner = None
        show_choice = False
        win_line = []

    # Winner check
    def check_winner(b):
        # Rows
        for r in range(3):
            if b[r][0] == b[r][1] == b[r][2] != "":
                return b[r][0], [(r, 0), (r, 1), (r, 2)]

        # Columns
        for c in range(3):
            if b[0][c] == b[1][c] == b[2][c] != "":
                return b[0][c], [(0, c), (1, c), (2, c)]

        # Diagonals
        if b[0][0] == b[1][1] == b[2][2] != "":
            return b[0][0], [(0, 0), (1, 1), (2, 2)]

        if b[0][2] == b[1][1] == b[2][0] != "":
            return b[0][2], [(0, 2), (1, 1), (2, 0)]

        return None, []

    # AI Move (random)
    def ai_move():
        empty = [(r, c) for r in range(3) for c in range(3) if board[r][c] == ""]
        if empty:
            r, c = random.choice(empty)
            board[r][c] = ai
            animate_piece(ai.upper(), c * 200 + 70, r * 200 + 50)
            play_click()

    while run:
        screen.fill(WHITE)

        # Draw grid
        pygame.draw.line(screen, BLACK, (200, 0), (200, 600), 5)
        pygame.draw.line(screen, BLACK, (400, 0), (400, 600), 5)
        pygame.draw.line(screen, BLACK, (0, 200), (600, 200), 5)
        pygame.draw.line(screen, BLACK, (0, 400), (600, 400), 5)

        # Scoreboard
        score_text = small_font.render(f"Score  X:{x_score}   O:{o_score}", True, BLACK)
        screen.blit(score_text, (200, 610))

        # Draw X/O
        for r in range(3):
            for c in range(3):
                piece = board[r][c]
                if piece != "":
                    color = RED if (r, c) in win_line else BLACK
                    text = font.render(piece.upper(), True, color)
                    screen.blit(text, (c * size + 70, r * size + 50))

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            # Player move
            if not game_over and not show_choice and player == human:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = pygame.mouse.get_pos()
                    row = my // 200
                    col = mx // 200

                    if row < 3 and col < 3 and board[row][col] == "":
                        board[row][col] = human
                        play_click()
                        animate_piece(human.upper(), col * 200 + 70, row * 200 + 50)

                        winner, win_line = check_winner(board)
                        if winner:
                            game_over = True
                            show_choice = True
                            play_win()
                            if winner == "x": x_score += 1
                            else: o_score += 1
                        else:
                            player = ai

        # AI turn
        if not game_over and player == ai:
            pygame.time.delay(300)
            ai_move()
            winner, win_line = check_winner(board)
            if winner:
                game_over = True
                show_choice = True
                play_win()
                if winner == "x": x_score += 1
                else: o_score += 1
            else:
                player = human

        # Winner message
        if game_over:
            msg = f"{winner.upper()} Wins!"
            win_text = msg_font.render(msg, True, RED)
            screen.blit(win_text, (170, 250))

        # YES / NO restart buttons
        if show_choice:
            pygame.draw.rect(screen, (200, 255, 200), (150, 500, 120, 55), border_radius=20)
            pygame.draw.rect(screen, (255, 200, 200), (330, 500, 120, 55), border_radius=20)

            yes_text = msg_font.render("YES", True, BLACK)
            no_text = msg_font.render("NO", True, BLACK)

            screen.blit(yes_text, (165, 505))
            screen.blit(no_text, (355, 505))

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()

                if 150 < mx < 270 and 500 < my < 555:
                    reset_game()

                if 330 < mx < 450 and 500 < my < 555:
                    run = False

        # Footer
        footer = small_font.render("Made by AdminXpert", True, BLACK)
        screen.blit(footer, (190, 665))

        pygame.display.update()

    pygame.quit()




def open_web():
    st.title("Open Web Page")
    url_link = st.text_input("Enter the url link you want to open :")
    if st.button("Open"):
        if url_link:
            try:
                webbrowser.open_new_tab(url_link)
                st.success("Opened in new tab")
            except Exception as e:
                st.error(f"Failed to open URL: {e}")
        else:
            st.error("Enter a valid URL")


def audio_to_text():
    st.title("Audio to Text Converter")
    mic = sr.Recognizer()
    audio_checkbox = st.checkbox("Give audio input")
    if audio_checkbox:
        with sr.Microphone() as source:
            st.write("Start speaking ... (listening)")
            try:
                voice = mic.listen(source, timeout=5, phrase_time_limit=10)
                text = mic.recognize_google(voice)
                st.write("Converted text:")
                st.write(text)
                st.success("Audio converted to text successfully")
            except sr.WaitTimeoutError:
                st.error("Listening timed out")
            except Exception as e:
                st.error(f"Recognition error: {e}")


def text_to_audio():
    st.title("Text To Audio Generator")
    text = st.text_input("Enter the text")
    if st.button("Speak"):
        if text:
            pts.speak(text)


def what_msg():
    st.title("Whatsapp Message")
    phone_number = st.text_input("Enter the number with the country code +91: ")
    text_msg = st.text_area("Enter the message :")
    if st.button("Send WhatsApp (instant)"):
        if not phone_number or not text_msg:
            st.error("Enter both phone number and message")
            return
        try:
            
            pywhatkit.sendwhatmsg_instantly(phone_number, text_msg, wait_time=10, tab_close=True)
            st.success("WhatsApp message request sent (web.whatsapp must be logged in)")
        except Exception as e:
            st.error(f"WhatsApp send failed: {e}")



def home_page():
    st.title("Home Page")
    st.header("Welcome to Tech-Nanha All-in-One App")
    
    st.subheader("Contact Info")
    st.write("**Name:** Abhinash Kumar")
    st.write("**Gmail:** abcom099787@gmail.com")
    st.write("**GitHub:** [github.com/abhinashkumarin](https://github.com/abhinashkumarin)")
    st.write("**Portfolio:** [tech-nanha.vercel.app](https://tech-nanha.vercel.app/)")
    st.write("**LinkedIn:** [linkedin.com/in/abhinash-kumar-833b82331](https://www.linkedin.com/in/abhinash-kumar-833b82331/)")

def main_router(choice):
    if choice == "Calculator":
        calculator()
    elif choice == "ATM Machine":
        atm()
    elif choice == "Leap/Normal Year":
        check_year()
    elif choice == "Number check":
        check_num()
    elif choice == "Movie Ticket":
        movie_ticket()
    elif choice == "Conversions":
        conversion()
    elif choice in ("Open webpage", "Open Web Page", "Website opening"):
        open_web()
    elif choice == "Palindrome Number":
        palindrome()
    elif choice == "Email":
        email_msg()
    elif choice == "Game":
        game_external()
    elif choice == "Audio to text":
        audio_to_text()
    elif choice == "Text to audio":
        text_to_audio()
    elif choice == "Whatsapp Message":
        what_msg()
    else:
        home_page()

main_router(selectbox)