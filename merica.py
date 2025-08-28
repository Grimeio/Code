import sys
import time
import random
import os
import cv2

# --------------------------
# ASCII VIDEO SECTION
# --------------------------

ASCII_CHARS = "@%#*+=-:. "

def frame_to_ascii(frame, new_width=80):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    height, width = gray.shape
    aspect_ratio = height / width
    new_height = int(aspect_ratio * new_width * 0.55)
    resized = cv2.resize(gray, (new_width, new_height))

    ascii_frame = ""
    for row in resized:
        for pixel in row:
            index = min(pixel // 25, len(ASCII_CHARS) - 1)
            ascii_frame += ASCII_CHARS[index]
        ascii_frame += "\n"
    return ascii_frame

def clear_console():
    # Works in VS Code terminal and most terminals
    print("\033c", end="")

def play_ascii_video(video_path):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Cannot open {video_path}.")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    delay = 1 / fps if fps > 0 else 0.03

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        ascii_frame = frame_to_ascii(frame, new_width=80)  # bigger size
        clear_console()
        print(ascii_frame)
        time.sleep(delay)

    cap.release()

def play_local_video(filename):
    if not os.path.exists(filename):
        print(f"{filename} not found!")
        return
    play_ascii_video(filename)

# Set your local ASCII video files
VICTORY_FILE = os.path.join(os.getcwd(), "victory.mp4")
GAMEOVER_FILE = os.path.join(os.getcwd(), "gameover.mp4")

# --------------------------
# GAME SECTION
# --------------------------

def write(*args):
    for arg in args:
        for char in arg:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(.03)

gas = 15
miles = 0
hitman_distance = -40
done = False
result = None  # Track the game result

write("Your country needs you brave citizen!\nGet the nuclear launch codes to the president so he can launch them!\nThere is a Russian Hitman coming after you so you must move quickly!\nBut be careful, there are also spies everywhere trying to take you out as well!\n")

while not done:
    if gas <= 0 or miles >= 100:
        break
    print("You have 6 options:\n1. Fill up on gas and snacks at the local gas station.\n2. Take a shortcut through the dark alleyway.\n3. Go through the busy downtown area.\n4. Stop and ask for directions.\n5. Check status\n0. Quit")
    choice = input("What do you do? (1-6) ")
    os.system('cls' if os.name == 'nt' else 'clear')

    if choice == "1":
        write("You stop at the gas station to fill up on gas and snacks.\nYou feel refreshed and ready to continue your mission!\n")
        gas += 10
        hitman_distance += random.randint(4, 7)
    elif choice == "2":
        spy_encounter = random.randint(1, 10)
        if spy_encounter < 6:
            write("You take the shortcut through the dark alleyway.\nYou manage to avoid any spies and make it through safely.\n")
            gas -= 3
            miles += random.randint(10, 20)
            hitman_distance += random.randint(4, 7)
        elif 6 <= spy_encounter <= 9:
            write("You take the shortcut through the dark alleyway.\nYou encounter a spy who tries to take you out!\nYou manage to escape but lose some gas in the process.\n")
            gas -= 5
            miles += random.randint(6, 10)
            hitman_distance += random.randint(4, 7)
        else:
            write("A spy caught you!\nGame over.\n")
            result = "gameover"
            break
    elif choice == "3":
        write("You go through the busy downtown area.\nYou manage to avoid the spies and make it through safely.\n")
        gas -= 2
        miles += random.randint(3, 10)
        hitman_distance += random.randint(4, 7)
    elif choice == "4":
        write("You stop to ask for directions.\nA spy overhears you and takes you out!\nGame over.\n")
        result = "gameover"
        break
    elif choice == "5":
        write(f"You have travelled {miles}.\nYour current gas is {gas}.\nThe Russian Hitman is {abs(hitman_distance)} miles behind you.\n")
    elif choice == "0":
        write("You have chosen to quit the mission.\nGame over.\n")
        result = "gameover"
        break
    elif choice == "6": # Easter egg option
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a surge of patriotism and energy!\n")
        gas += 5
        miles += 5
        hitman_distance += 5
    elif choice == "007": # James Bond reference
        write("Easter Egg Found! You have discovered the secret option!\nYou feel like a true secret agent!\n")
        gas += 10
        miles += 10
        hitman_distance += 10
    elif choice == "42": # The answer to life, the universe, and everything
        write("Easter Egg Found! You have discovered the secret option!\nYou feel enlightened and ready to continue your mission!\n")
        gas += 7
        miles += 7
        hitman_distance += 7
    elif choice == "69": # Popular culture reference
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a surge of confidence and energy!\n")
        gas += 6
        miles += 6
        hitman_distance += 6
    elif choice == "420": # Cannabis culture
        write("Easter Egg Found! You have discovered the secret option!\nYou feel relaxed and ready to continue your mission!\n")
        gas += 4
        miles += 4
        hitman_distance += 4
    elif choice == "1337": # Leet speak
        write("Easter Egg Found! You have discovered the secret option!\nYou feel like a true hacker!\n")
        gas += 13
        miles += 13
        hitman_distance += 13
    elif choice == "666": # Number of the beast
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a dark power coursing through you!\n")
        gas += 6
        miles += 6
        hitman_distance += 6
    elif choice == "911": # Emergency number
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a sense of urgency and determination!\n")
        gas += 9
        miles += 1
        hitman_distance += 1
    elif choice == "1234": # Simple sequence
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a sense of order and structure!\n")
        gas += 1
        miles += 2
        hitman_distance += 3
    elif choice == "314": # Pi
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a sense of mathematical precision!\n")
        gas += 3
        miles += 1
        hitman_distance += 4
    elif choice == "2718": # Euler's number
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a sense of exponential growth!\n")
        gas += 2
        miles += 7
        hitman_distance += 1
    elif choice == "8675309": # Jenny's number
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a sense of nostalgia and energy!\n")
        gas += 8
        miles += 6
        hitman_distance += 7
    elif choice == "555": # Fictional phone number prefix
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a sense of mystery and intrigue!\n")
        gas += 5
        miles += 5
        hitman_distance += 5
    elif choice == "999": # Emergency number in some countries
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a sense of urgency and determination!\n")
        gas += 9
        miles += 9
        hitman_distance += 9
    elif choice == "Merica": # Patriotic reference
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a surge of patriotism and energy!\n")
        gas += 7
        miles += 7
        hitman_distance += 7
    elif choice == "Metallica": # Band reference
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a surge of rock and roll energy!\n")
        gas += 10000
        miles += 90
        hitman_distance -= 99
    elif choice == "Zachary's Secret Cheat Code To Win the Game": # Personal easter egg
        write("Easter Egg Found! You have discovered the secret option!\nYou feel an overwhelming sense of power and invincibility!\n")
        gas += 1000
        miles += 100
        hitman_distance -= 1000
    elif choice == "gang": #Test Video
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a surge of confidence and energy!\n")
        play_local_video(os.path.join(os.getcwd(), "gang.mp4"))
    elif choice == "rickroll": #Test Video
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a surge of confidence and energy!\n")
        play_local_video(os.path.join(os.getcwd(), "rickroll.mp4"))
    elif choice == "buried": #For fun
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a surge of confidence and energy!\n")
        play_local_video(os.path.join(os.getcwd(), "buried.mp4"))
    elif choice == "cosmic": #For fun
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a surge of confidence and energy!\n")
        play_local_video(os.path.join(os.getcwd(), "cosmic.mp4"))
    elif choice == "bee": #Why not
        write("Easter Egg Found! You have discovered the secret option!\nYou feel a surge of confidence and energy!\n")
        play_local_video(os.path.join(os.getcwd(), "bee.mp4"))
    else:
        write("Invalid choice. Please choose a number between 1 and 6.\n")

    # Random events
    if choice in ["1", "2", "3"]:
        random_event = random.randint(1, 21)
        if random_event == 1:
            write("You found a hidden stash of gas!\nYou fill up your tank and feel ready to continue your mission!\n")
            gas += 5
        elif random_event == 2:
            write("You encounter a spy who tries to take you out!\nYou manage to escape but lose some gas in the process.\n")
            gas -= 3
        elif random_event == 3:
            write("You hit a pothole and lose some gas!\n")
            gas -= 2
        elif random_event == 4:
            write("You find a shortcut that saves you some miles!\n")
            miles += 5
        elif random_event == 5:
            write("You encounter a roadblock and have to turn back!\nYou lose some miles in the process.\n")
            miles -= 5
        elif random_event == 6:
            write("You find a friendly local who gives you directions!\nYou feel more confident in your mission!\n")
            miles += 3
        elif random_event == 7:
            write("You encounter a group of protesters who block your way!\nYou manage to get through but lose some gas in the process.\n")
            gas -= 2
        elif random_event == 8:
            write("You find a hidden tunnel that saves you some miles!\n")
            miles += 7
        elif random_event == 9:
            write("You cruise through a scenic route and feel refreshed!\n")
            gas += 1
        elif random_event == 10:
            write("You encounter a police checkpoint!\nYou manage to get through but lose some gas in the process.\n")
            gas -= 2
        elif random_event == 11:
            write("You blow a tire and lose some gas!\n")
            gas -= 3
        elif random_event == 12:
            write("You place spikes on the road to slow down the Russian Hitman!\n")
            hitman_distance -= 5
        elif random_event == 13:
            write("You listen to patriotic music and feel motivated!\n")
            gas += 2
        elif random_event == 14:
            write("You encounter a detour that adds some miles to your journey!\n")
            miles -= 3
        elif random_event == 15:
            write("You find a hidden gas station and fill up your tank!\n")
            gas += 5
        elif random_event == 16:
            write("You pull over to help a stranded motorist!\nYou feel good about helping others!\n")
            gas -= 2
            miles += 2
        elif random_event == 17:
            write("You meet a fellow patriot who gives you a pep talk!\nYou feel more confident in your mission!\n")
            gas += 2
        elif random_event == 18:
            write("You encounter a road construction that slows you down!\nYou lose some miles in the process.\n")
            miles -= 4
        elif random_event == 19:
            write("You meet Arnold Schwarzenegger who gives you a ride!\nYou feel like a true action hero!\n")
            miles += 10
        elif random_event == 20:
            write("DJ himself appears and tries to take you out!\nYou manage to escape but lose a lot of gas in the process.\n")
            gas -= 7
            hitman_distance += 10
        elif random_event == 21:
            write("You meet Arber Sulaj")
            arber_encounter = random.randint(1, 10)
            if arber_encounter == 1:
                write("Arber Sulaj gives you a ride!\nYou feel like a true action hero!\n")
                miles += 15
            elif arber_encounter == 2:
                write("Arber Sulaj gives you some gas!\nYou feel refreshed and ready to continue your mission!\n")
                gas += 10
            elif arber_encounter == 3:
                write("Arber Sulaj gives you both a ride and some gas!\nYou feel like a true action hero and ready to continue your mission!\n")
                miles += 10
                gas += 5
            elif 4 <= arber_encounter <= 8:
                write("Arber Sulaj is a spy who tries to take you out!\nYou manage to escape but lose some gas in the process.\n")
                gas -= 5
                miles += random.randint(6, 10)
                hitman_distance += random.randint(4, 7)
            elif 9 <= arber_encounter <= 10:
                write("Arber Sulaj is a spy who caught you!\nGame over.\n")

    # Check end conditions
    if gas <= 0:
        write("You have run out of gas and can no longer continue your mission.\nGame over.\n")
        result = "gameover"
        break
    if hitman_distance >= 0:
        write("The Russian Hitman has caught up to you!\nGame over.\n")
        result = "gameover"
        break
    if miles >= 100:
        write("Congratulations! You have successfully delivered the nuclear launch codes to the president and saved the country!\n")
        result = "victory"
        break

# --------------------------
# PLAY ENDING VIDEO
# --------------------------
if result == "victory":
    play_local_video(VICTORY_FILE)
elif result == "gameover":
    play_local_video(GAMEOVER_FILE)