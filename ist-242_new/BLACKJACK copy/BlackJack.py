import random
import os
from tkinter import *
from PIL import ImageTk, Image, ImageDraw

CARD_DECK_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "CardDeckSmall"
)

# One value per numbered PNG file.
# 1-4 = 10s; 5-36 = 2s through 9s; 37-40 = Aces;
# 41-52 = Jacks, Kings, Queens.
CARD_VALUES = (
    [10] * 4
    + [value for value in range(2, 10) for _ in range(4)]
    + [11] * 4
    + [10] * 12
)

ACE_CARDS = {37, 38, 39, 40}

deck = []
playerHand = []
dealerHand = []
playerImg = []
dealerImg = []

game_over = False
dealer_card_hidden = True
dealer_drawing = False


def createDeckofCards():
    global deck
    deck = list(range(1, 53))
    random.shuffle(deck)


def draw_card(hand, image_list):
    # The next round is responsible for shuffling a depleted deck.
    if not deck:
        return False

    selected_index = random.randrange(len(deck))
    card_number = deck.pop(selected_index)

    hand.append(card_number)
    image_list.append(NewCard(card_number))
    return True


def Deal(dealCount, hand, image_list):
    for _ in range(dealCount):
        if not draw_card(hand, image_list):
            return False
    return True


def NewCard(card_number):
    image_path = os.path.join(CARD_DECK_DIR, f"{card_number}.png")
    return ImageTk.PhotoImage(Image.open(image_path))


def hand_value(hand):
    total = sum(CARD_VALUES[card - 1] for card in hand)
    ace_count = sum(1 for card in hand if card in ACE_CARDS)

    # An Ace starts as 11. Change it to 1 if the hand would bust.
    while total > 21 and ace_count > 0:
        total -= 10
        ace_count -= 1

    return total


def is_blackjack(hand):
    return len(hand) == 2 and hand_value(hand) == 21


def shown_card_value(card):
    """Return the Blackjack value for the dealer's face-up card."""
    if card in ACE_CARDS:
        return "Ace (1 or 11)"
    return str(CARD_VALUES[card - 1])


def set_play_buttons(state):
    hit_button.config(state=state)
    stand_button.config(state=state)


def update_scores():
    player_score.set(f"Player: {hand_value(playerHand)}")

    if dealer_card_hidden:
        # The up-card value is known, but the running total is hidden until
        # the player stands and the hole card is revealed.
        dealer_score.set(f"Dealer shows: {shown_card_value(dealerHand[0])}")
    else:
        dealer_score.set(f"Dealer: {hand_value(dealerHand)}")

    deck_count.set(f"Cards left: {len(deck)}")


def clear_cards():
    for widget in dealer_frame.winfo_children():
        widget.destroy()

    for widget in player_frame.winfo_children():
        widget.destroy()


def display_cards():
    clear_cards()

    # Dealer: second card is a blue card back until the player stands.
    for index, image in enumerate(dealerImg):
        if index == 1 and dealer_card_hidden:
            Label(dealer_frame, image=card_back_img, bg="green").grid(
                row=0, column=index, padx=5
            )
        else:
            card_label = Label(dealer_frame, image=image, bg="green")
            card_label.image = image
            card_label.grid(row=0, column=index, padx=5)

    # Player: always show every card.
    for index, image in enumerate(playerImg):
        card_label = Label(player_frame, image=image, bg="green")
        card_label.image = image
        card_label.grid(row=0, column=index, padx=5)

    update_scores()


def finish_game():
    global game_over, dealer_drawing, dealer_card_hidden

    player_total = hand_value(playerHand)
    dealer_total = hand_value(dealerHand)
    dealer_card_hidden = False

    if player_total > 21:
        result.set("Bust! Dealer wins.")
    elif dealer_total > 21:
        result.set("Dealer busts — you win!")
    elif player_total > dealer_total:
        result.set("You win!")
    elif dealer_total > player_total:
        result.set("Dealer wins.")
    else:
        result.set("Push — tie game.")

    game_over = True
    dealer_drawing = False
    set_play_buttons(DISABLED)


def finish_naturals():
    """Resolve the two-card blackjack hands dealt at the start of a round."""
    global game_over, dealer_drawing

    player_blackjack = len(playerHand) == 2 and hand_value(playerHand) == 21
    dealer_blackjack = len(dealerHand) == 2 and hand_value(dealerHand) == 21

    if player_blackjack and dealer_blackjack:
        result.set("Push — both have blackjack.")
    elif player_blackjack:
        result.set("Blackjack! You win!")
    else:
        result.set("Dealer blackjack — dealer wins.")

    game_over = True
    dealer_drawing = False
    set_play_buttons(DISABLED)


def PlayerDeal():
    global game_over, dealer_card_hidden

    if game_over:
        return

    if not draw_card(playerHand, playerImg):
        result.set("Deck is empty — start a new game to shuffle.")
        set_play_buttons(DISABLED)
        return
    display_cards()

    if hand_value(playerHand) > 21:
        dealer_card_hidden = False
        display_cards()
        finish_game()


def dealer_draw_next():
    """Draw one dealer card at a time so each draw is visible."""
    if not dealer_drawing:
        return

    if hand_value(dealerHand) < 17:
        if not draw_card(dealerHand, dealerImg):
            finish_game()
            result.set("Deck is empty — start a new game to shuffle.")
            return
        display_cards()
        window.after(500, dealer_draw_next)
    else:
        finish_game()


def Stand():
    global dealer_card_hidden, dealer_drawing

    if game_over:
        return

    dealer_card_hidden = False
    display_cards()
    set_play_buttons(DISABLED)

    # Dealer draws one card every half second until reaching 17 or more.
    dealer_drawing = True
    window.after(500, dealer_draw_next)


def NewGame():
    global playerHand, dealerHand, playerImg, dealerImg
    global game_over, dealer_card_hidden, dealer_drawing

    # Keep using the same deck from earlier rounds.  A fresh shuffle happens
    # only after it is empty (or too low to deal the next four-card opening).
    shuffled = len(deck) < 4
    if shuffled:
        createDeckofCards()

    playerHand = []
    dealerHand = []
    playerImg = []
    dealerImg = []

    game_over = False
    dealer_card_hidden = True
    dealer_drawing = False

    Deal(2, dealerHand, dealerImg)
    Deal(2, playerHand, playerImg)

    result.set("Deck shuffled." if shuffled else "")
    set_play_buttons(NORMAL)

    display_cards()

    # A player blackjack ends the round immediately. The dealer's hole-card
    # total stays hidden until the player stands.
    if is_blackjack(playerHand):
        dealer_card_hidden = False
        display_cards()
        finish_naturals()


window = Tk()
window.title("Black Jack Game")
window.geometry("850x600")
window.configure(background="green")

# A program-created blue card back, since no card-back PNG was attached.
back_image = Image.new("RGB", (57, 100), "#1666c5")
back_draw = ImageDraw.Draw(back_image)
back_draw.rectangle((3, 3, 53, 96), outline="white", width=2)
card_back_img = ImageTk.PhotoImage(back_image)

player_score = StringVar()
dealer_score = StringVar()
deck_count = StringVar()
result = StringVar()

Label(window, text="BLACK JACK", bg="green", font=("Arial", 20, "bold")).place(
    relx=0.5, rely=0.03, anchor=N
)

Label(window, textvariable=dealer_score, bg="green", font=("Arial", 13)).place(
    relx=0.1, rely=0.16, anchor=NW
)

dealer_frame = Frame(window, bg="green")
dealer_frame.place(relx=0.12, rely=0.22, anchor=NW)

Label(window, textvariable=player_score, bg="green", font=("Arial", 13)).place(
    relx=0.1, rely=0.53, anchor=NW
)

player_frame = Frame(window, bg="green")
player_frame.place(relx=0.12, rely=0.59, anchor=NW)

Label(window, textvariable=deck_count, bg="green").place(
    relx=0.82, rely=0.84, anchor=SW
)

Label(window, textvariable=result, bg="green", font=("Arial", 16, "bold")).place(
    relx=0.5, rely=0.78, anchor=CENTER
)

hit_button = Button(window, text="HIT", command=PlayerDeal)
hit_button.place(relheight=0.08, relwidth=0.18, relx=0.38, rely=0.92, anchor=S)

stand_button = Button(window, text="STAND", command=Stand)
stand_button.place(relheight=0.08, relwidth=0.18, relx=0.58, rely=0.92, anchor=S)

Button(window, text="NEW GAME", command=NewGame).place(
    relheight=0.06, relwidth=0.14, relx=0.82, rely=0.92, anchor=S
)

NewGame()
window.mainloop()
