from tkinter import *
import pandas as pd
import random

BACKGROUND_COLOR = "#B1DDC6"
card_front_filepath = "images/card_front.png"
card_back_filepath = "images/card_back.png"
true_button_filepath = "images/right.png"
false_button_filepath = "images/wrong.png"

card = None
flip_timer_id = None
flashcards = []

# ---------------------------- GENERATE FLASHCARD ------------------------------- #
df = pd.read_csv("data/french_words.csv")



def build_flashcards():
    global flashcards

    flashcards = []
    cards_by_row_index = {}

    for row_index, row in df.iterrows():
        cards_by_row_index[row_index] = row.to_dict()

    for row_index in cards_by_row_index:
        flashcards.append(cards_by_row_index[row_index])

    return flashcards



def choose_flashcard():
    global card

    try:
        card = random.choice(flashcards)
    except IndexError:
        card = None

    return card


build_flashcards()
choose_flashcard()
# ---------------------------- FLIP CARD ------------------------------- #

def flip_card():
    canvas.create_image(400, 263, image=card_back)
    canvas.create_text(400, 150, text="English", fill="black", font=("Arial", 40, "italic"))
    canvas.create_text(400, 263, text=card["English"], fill="black", font=("Arial", 60, "bold"))

# ---------------------------- LEARNED OR NOT LEARNED FLASHCARD ------------------------------- #

def correct():
    global flip_timer_id

    if card is not None:
        entry = f"English: {card['English']}  |  French: {card['French']}\n"

        with open("correct_cards.txt", "a+") as file:
            file.seek(0)

            if entry not in file:
                file.write(entry)
            flashcards.remove(card)

    choose_flashcard()
    canvas.delete("all")

    if card is None:
        window.after_cancel(flip_timer_id)
        canvas.create_text(400, 263, text="Finished!", font=("Arial", 40))
        return
    else:
        canvas.create_image(400, 263, image=card_front)
        canvas.create_text(400, 150, text="French", fill="black", font=("Arial", 40, "italic"))
        canvas.create_text(400, 263, text=card["French"], fill="black", font=("Arial", 60, "bold"))
        window.after_cancel(flip_timer_id)
        flip_timer_id = window.after(3000, flip_card)



def incorrect():
    global flip_timer_id

    if card is None:
        window.after_cancel(flip_timer_id)
        canvas.create_text(400, 263, text="Finished!", font=("Arial", 40))
        return
    else:
        choose_flashcard()
        canvas.delete("all")
        canvas.create_image(400, 263, image=card_front)
        canvas.create_text(400, 150, text="French", fill="black", font=("Arial", 40, "italic"))
        canvas.create_text(400, 263, text=card["French"], fill="black", font=("Arial", 60, "bold"))
        window.after_cancel(flip_timer_id)
        flip_timer_id = window.after(3000, flip_card)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

canvas = Canvas(width=800, height=526, highlightthickness=0, bg=BACKGROUND_COLOR)

card_front = PhotoImage(file=card_front_filepath)
card_back = PhotoImage(file=card_back_filepath)
true_button_image = PhotoImage(file=true_button_filepath)
false_button_image = PhotoImage(file=false_button_filepath)

canvas.create_image(400, 263, image=card_front)
canvas.grid(column=0, row=0, columnspan=2)

# ---------------------------- BUTTONS ------------------------------- #

true_button = Button(image=true_button_image, highlightthickness=0, borderwidth=0, bg=BACKGROUND_COLOR, command=correct)
true_button.grid(column=0, row=1)

false_button = Button(image=false_button_image, highlightthickness=0, borderwidth=0, bg=BACKGROUND_COLOR, command=incorrect)
false_button.grid(column=1, row=1)

# ---------------------------- BUTTONS ------------------------------- #

current_language = canvas.create_text(400, 150, text="French", fill="black", font=("Arial", 40, "italic"))
current_word = canvas.create_text(400, 263, text=card["French"], fill="black", font=("Arial", 60, "bold"))

flip_timer_id = window.after(3000, flip_card)

window.mainloop()