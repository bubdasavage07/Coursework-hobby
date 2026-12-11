# Blackjack for education, version: 20261210
import os
import random
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import ImageTk, Image
import BlackjackAdvisor as agent

CARD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CardDeckSmall")

Xpos = 100
XposD = 100
deck = []          # deck of cards, each card has an assigned integer number
playerHand = []    # cards in the player's hand
dealerHand = []    # cards in the dealer's hand
playerImg = []     # PhotoImage objects for the player's hand
dealerImg = []     # PhotoImage objects for the dealer's hand
cardcounter = 2
cardcounterD = 2
round_over = False
dealer_hole_label = None
dealer_back_img = None

dealerCardValues = []  # numerical value of dealer's cards, in order
playerCardValues = []  # numerical value of player's cards, in order

# Verify indices 36-39 (Aces = 11) and 40-51 (10s) match your ./CardDeckSmall/1.png..52.png order.
cardValue = [
    10, 10, 10, 10, 2, 2, 2, 2, 3, 3, 3, 3,
    4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7,
    7, 7, 8, 8, 8, 8, 9, 9, 9, 9, 11, 11, 11, 11,
    10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10
]

def countDeck():
    return f"Number of cards left: {len(deck)}"


def createDeckofCards():
    deck.clear()
    for i in range(1, 53):
        deck.append(i)


def NewCard(card_id):
    """Load and return a Tkinter PhotoImage for the given card ID."""
    return ImageTk.PhotoImage(Image.open(os.path.join(CARD_DIR, f"{card_id}.png")))


def get_card_back():
    """Load a card-back image if present, or create a simple placeholder back."""
    global dealer_back_img
    if dealer_back_img is not None:
        return dealer_back_img

    back_path = os.path.join(CARD_DIR, "back.png")
    if os.path.exists(back_path):
        dealer_back_img = ImageTk.PhotoImage(Image.open(back_path))
    else:
        placeholder = Image.new("RGB", (70, 100), color="#1e3a8a")
        dealer_back_img = ImageTk.PhotoImage(placeholder)
    return dealer_back_img


def clear_card_labels():
    for widget in window.winfo_children():
        if isinstance(widget, Label) and widget.cget("image"):
            widget.destroy()


def Deal(deal_count, deck, hand, img_hand, hand_values, card_values):
    """Deal `deal_count` cards from `deck` into `hand`, `img_hand`, and `hand_values`."""
    for _ in range(deal_count):
        if not deck:
            break

        idx = random.randrange(len(deck))
        card = deck.pop(idx)

        hand.append(card)
        img_hand.append(NewCard(card))
        hand_values.append(card_values[card - 1])


def NewDeal():
    global Xpos, XposD, round_over, dealer_hole_label

    Xpos = 100
    XposD = 100
    round_over = False

    Label(window, image=dealerImg[0]).place(anchor="n", x=XposD, y=150)
    XposD = 175
    dealer_hole_label = Label(window, image=get_card_back())
    dealer_hole_label.place(anchor="n", x=XposD, y=150)
    print("Dealer card values (upcard visible):", dealerCardValues[0], "| hole hidden")

    Label(window, image=playerImg[0]).place(anchor="n", x=Xpos, y=340)
    Xpos += 75
    Label(window, image=playerImg[1]).place(anchor="n", x=Xpos, y=340)
    print("Player card values:", playerCardValues)

    playerTotal = hand_total(playerCardValues)
    dealerTotal = hand_total(dealerCardValues)

    # Resolve natural Blackjack on initial deal before normal play continues
    if playerTotal == 21 and dealerTotal == 21:
        reveal_dealer_hole_card()
        round_over = True
        messagebox.showinfo("BLACKJACK!", "Both Player and Dealer have Blackjack! Push (tie).")
    elif playerTotal == 21:
        reveal_dealer_hole_card()
        round_over = True
        messagebox.showinfo("BLACKJACK!", "Player has Blackjack! Player wins!")
    elif dealerTotal == 21:
        reveal_dealer_hole_card()
        round_over = True
        messagebox.showinfo("BLACKJACK!", "Dealer has Blackjack! Dealer wins!")


def reveal_dealer_hole_card():
    if dealer_hole_label is not None and len(dealerImg) > 1:
        dealer_hole_label.config(image=dealerImg[1])

def adjust_aces_in_hand(values):
    """Downgrade active 11s to 1s in-place if the hand exceeds 21."""
    while sum(values) > 21 and 11 in values:
        ace_idx = values.index(11)  # first Ace currently valued at 11
        values[ace_idx] = 1

def PlayerDeal():
    global Xpos, playerHand, playerImg, cardcounter, round_over

    if round_over:
        messagebox.showinfo("Round Over", "This round has ended. Click RESET for a new hand.")
        return

    Xpos += 75
    Deal(1, deck, playerHand, playerImg, playerCardValues, cardValue)
    adjust_aces_in_hand(playerCardValues)
    Label(window, image=playerImg[cardcounter]).place(anchor="n", x=Xpos, y=340)
    deck_label.config(text=countDeck())
    cardcounter += 1

    print("Player selected to add cards:", playerCardValues)
    plyrTotal = hand_total(playerCardValues)
    print("Player total:", plyrTotal)

    if plyrTotal > 21:
        round_over = True
        reveal_dealer_hole_card()
        messagebox.showwarning(
            "BUSTED!!",
            f"Your total is {plyrTotal}. Dealer wins!",
            parent=window
        )


def DealerDeal():
    global XposD, dealerHand, dealerImg, cardcounterD

    if not deck:
        return

    XposD += 75
    Deal(1, deck, dealerHand, dealerImg, dealerCardValues, cardValue)
    adjust_aces_in_hand(dealerCardValues)
    Label(window, image=dealerImg[cardcounterD]).place(anchor="n", x=XposD, y=150)
    deck_label.config(text=countDeck())
    cardcounterD += 1

    print("Dealer selected to add cards:", dealerCardValues)
    dealerTotal = hand_total(dealerCardValues)
    print("Dealer total:", dealerTotal)

    if dealerTotal > 21:
        messagebox.showwarning(
            "BUSTED!!",
            f"Dealer's total is {dealerTotal}",
            parent=window
        )


def Stand():
    global round_over

    if round_over:
        messagebox.showinfo("Round Over", "This round has ended. Click RESET for a new hand.")
        return

    if hand_total(playerCardValues) > 21:
        round_over = True
        messagebox.showinfo("Already Busted", "You already busted—no need to stand. Click RESET.")
        return

    round_over = True
    reveal_dealer_hole_card()

    while hand_total(dealerCardValues) < 17 and deck:
        DealerDeal()

    playerTotal = hand_total(playerCardValues)
    dealerTotal = hand_total(dealerCardValues)

    if dealerTotal > 21:
        messagebox.showinfo("Winner", "Dealer busted! Player wins!")
    elif playerTotal > dealerTotal:
        messagebox.showinfo("Winner", f"Player wins! ({playerTotal} vs {dealerTotal})")
    elif dealerTotal > playerTotal:
        messagebox.showinfo("Winner", f"Dealer wins! ({dealerTotal} vs {playerTotal})")
    else:
        messagebox.showinfo("Winner", f"Push (tie) at {playerTotal}")


def hand_total(values):
    total = sum(values)
    aces = values.count(11)

    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    return total


def ResetGame():
    global deck
    global playerHand, dealerHand
    global playerImg, dealerImg
    global playerCardValues, dealerCardValues
    global cardcounter, cardcounterD
    global Xpos, XposD, round_over, dealer_hole_label

    if len(deck) < 4:
        createDeckofCards()

    playerHand.clear()
    dealerHand.clear()
    playerImg.clear()
    dealerImg.clear()
    playerCardValues.clear()
    dealerCardValues.clear()

    clear_card_labels()

    Xpos = 100
    XposD = 100
    cardcounter = 2
    cardcounterD = 2
    round_over = False
    dealer_hole_label = None

    Deal(2, deck, dealerHand, dealerImg, dealerCardValues, cardValue)
    Deal(2, deck, playerHand, playerImg, playerCardValues, cardValue)
    deck_label.config(text=countDeck())
    NewDeal()

advisor = agent.BlackjackAdvisor(total_fn=hand_total)
def Hint():
    advisor.show_hint(playerCardValues, dealerCardValues, round_over, parent=window)

# -------PROGRAM START-------------------
window = Tk()

width = 850
height = 600

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = (screen_width // 2) - (width // 2)
y = (screen_height // 2) - (height // 2)

window.geometry(f"{width}x{height}+{x}+{y}")
window.configure(background="green")
createDeckofCards()

Label(window, text="BLACK JACK").place(relx=0.5, anchor=N)

Label(window, text="Dealer:").place(relx=0.1, rely=0.2, anchor=NW)
Deal(2, deck, dealerHand, dealerImg, dealerCardValues, cardValue)

Label(window, text="Player:").place(relx=0.1, rely=0.55, anchor=SW)
Deal(2, deck, playerHand, playerImg, playerCardValues, cardValue)

deck_label = Label(window, text=countDeck())
deck_label.place(relx=0.1, rely=0.1, anchor=SW)

NewDeal()

Button(
    window,
    text="RESET",
    background="orange",
    command=ResetGame
).place(relheight=0.1, relwidth=0.1, relx=0.7, rely=0.15, anchor=SW)

Button(
    window,
    text="Dealer DEAL",
    command=DealerDeal
).place(relheight=0.1, relwidth=0.3, relx=0.5, rely=0.55, anchor=S)

Button(
    window,
    text="Player DEAL",
    command=PlayerDeal
).place(relheight=0.1, relwidth=0.3, relx=0.5, rely=0.9, anchor=S)

Button(
    window,
    text="STAND",
    background="lightblue",
    command=Stand
).place(relheight=0.1, relwidth=0.1, relx=0.75, rely=0.9, anchor=S)

Button(
    window,
    text="HINT",
    background="violet",
    command=Hint
).place(relheight=0.1, relwidth=0.1, relx=0.9, rely=0.9, anchor=S)

window.mainloop()
