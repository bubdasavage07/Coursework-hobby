#Blackjack for education, version: 20261203
import os
import random
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import ImageTk, Image

Xpos = 100
XposD = 100
deck = [] #deck of cards, each card has an assigned integer number
playerHand = [] # Number of cards in the players hand
dealerHand = [] # Number of cards in the dealers hand
playerImg = [] # Image of the cards in the players hand
dealerImg = [] # Image of the cards in the dealers hand
cardcounter = 2
cardcounterD = 2
cv = 0
dealerCardValues = [] # holds the numerical value of the dealers cards, in order 
playerCardValues = [] # holds the numerical value of the player cards, in order 

cardValue = [10, 10, 10, 10, 2, 2, 2, 2, 3, 3, 3, 3,
             4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7,
             7, 7, 8, 8, 8, 8, 9, 9, 9, 9, 11, 11, 11, 11,
             10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]

#popping the int values from the deck array should
  # handle the need to check for repeating card values
#def checkRepeat():
    #code

#place the 'popped' cards after each round in this function
#def discardPile():
    #code

def countDeck():
    return f"Number of cards left: {len(deck)}"

#Create a 52 card deck of integers
def createDeckofCards(): 
    for i in range(1, 53):
        deck.append(i)
    #print(deck)

'''
def randomize():
    rand = random.randint(0, 52)
    ifzero = random.randint(0, 52)
    if rand == 0:
        rand = (rand + ifzero + 1)/2
    return int(rand)
'''

def NewCard(card_id):
    """Load and return a Tkinter PhotoImage for the given card ID."""
    card_path = os.path.join(os.path.dirname(__file__), "CardDeckSmall", f"{card_id}.png")
    return ImageTk.PhotoImage(Image.open(card_path))


def Deal(deal_count, deck, hand, img_hand, hand_values, card_values):
    """Deal `deal_count` cards from `deck` into `hand`, `img_hand`, and `hand_values`."""
    for _ in range(deal_count):
        if not deck:
            break  # Prevent crash if the deck runs out

        idx = random.randrange(len(deck))
        card = deck.pop(idx)

        hand.append(card)
        img_hand.append(NewCard(card))
        hand_values.append(card_values[card - 1])

def NewDeal():
    global Xpos, XposD
    global playerImg, dealerImg
    global dealerCardValues, playerCardValues
            
    dealer1 = Label(window, image=dealerImg[0]).place(anchor='n',x=100, y=150)
    dealer2 = Label(window, image=dealerImg[1]).place(anchor='n',x=175, y=150)
    XposD = 175
    print("Dealer card values: ", dealerCardValues)
    
    player1 = Label(window, image=playerImg[0]).place(anchor='n', x=Xpos, y=340)
    Xpos = Xpos + 75
    player2 = Label(window, image=playerImg[1]).place(anchor='n', x=Xpos, y=340)
    print("Player card values: ", playerCardValues)
    
    playerTotal = hand_total(playerCardValues)
    dealerTotal = hand_total(dealerCardValues)
    
    if dealerTotal == 21:
        messagebox.showinfo(
            "BLACKJACK!",
            "Dealer has Blackjack!"
        )
    
    if playerTotal == 21:
        messagebox.showinfo(
            "BLACKJACK!",
            "Player has Blackjack!"
        )

def PlayerDeal():
    global Xpos, playerHand, playerImg, cardcounter
    Xpos = Xpos + 75
    Deal(1, deck, playerHand, playerImg, playerCardValues, cardValue)
    Label(window, image=playerImg[cardcounter]).place(anchor='n', x=Xpos, y=340)
    deck_label.config(text=countDeck())
    cardcounter += 1
    print("Player selected to add cards: ", playerCardValues)
    plyrTotal = hand_total(playerCardValues)
    print("Player total: " + str(plyrTotal))
    if plyrTotal > 21:
        messagebox.showwarning("BUSTED!!", "Your total is " + str(plyrTotal), parent=window, detail="Extra text")
        #messagebox.showinfo(title="Window Title", message="Your message here", **options)
        
def DealerDeal():
    global XposD, dealerHand, dealerImg, cardcounterD
    XposD += 75
    Deal(1, deck, dealerHand, dealerImg, dealerCardValues, cardValue)
    Label(window, image=dealerImg[cardcounterD]).place(anchor='n', x=XposD, y=150)
    deck_label.config(text=countDeck())
    cardcounterD += 1
    print("Dealer selected to add cards: ", dealerCardValues)
    dealerTotal = hand_total(dealerCardValues)
    print("Dealer total: " + str(dealerTotal))
    if dealerTotal > 21:
        messagebox.showwarning("BUSTED!!", "Dealer's total is " + str(dealerTotal), parent=window, detail="Extra text")
        #messagebox.showinfo(title="Window Title", message="Your message here", **options)

def Stand():

    while hand_total(dealerCardValues) < 17:
        DealerDeal()

    playerTotal = hand_total(playerCardValues)
    dealerTotal = hand_total(dealerCardValues)

    if dealerTotal > 21:
        messagebox.showinfo("Winner", "Player wins!")

    elif playerTotal > dealerTotal:
        messagebox.showinfo("Winner", "Player wins!")

    elif dealerTotal > playerTotal:
        messagebox.showinfo("Winner", "Dealer wins!")

    else:
        messagebox.showinfo("Winner", "Push (tie)")
        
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
    global Xpos, XposD

    deck.clear()

    playerHand.clear()
    dealerHand.clear()

    playerImg.clear()
    dealerImg.clear()

    playerCardValues.clear()
    dealerCardValues.clear()

    createDeckofCards()

    Xpos = 100
    XposD = 100

#-------PROGRAM START-------------------
window = Tk() #constructor
#window.geometry("850x600")
#window.eval('tk::PlaceWindow . center')

# Window size
width = 850
height = 600

def Hint():
    return print ("hit")


# Screen size
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

# Center position
x = (screen_width // 2) - (width // 2)
y = (screen_height // 2) - (height // 2)

# Set size and position
window.geometry(f"{width}x{height}+{x}+{y}")
window.configure(background = "green")
createDeckofCards()

#frm = ttk.Frame(window, padding=50)
#frm.grid(column=2, row=2)
Label(window, text="BLACK JACK").place(relx=0.5, anchor=N)

Label(window, text="Dealer:").place(relx=0.1, rely=0.2, anchor=NW)
Deal(2, deck, dealerHand, dealerImg, dealerCardValues, cardValue)
#print(dealerHand)

Label(window, text="Player:").place(relx=0.1, rely=0.55, anchor=SW)
Deal(2, deck, playerHand, playerImg, playerCardValues, cardValue)
#print(playerHand)
NewDeal()

#Label(window, text=countDeck()).place(relx=0.7, rely=0.85, anchor=SW)
deck_label = Label(window, text=countDeck())
deck_label.place(relx=0.1, rely=0.1, anchor=SW)

Button(
    window,
    text="RESET",
    background="orange",
    command=ResetGame).place(relheight=0.1, relwidth=0.1, relx=0.7, rely=0.15, anchor=SW)

Button(
    window,
    text="Dealer DEAL",
    command=DealerDeal).place(relheight=0.1, relwidth=0.3, relx=0.5, rely=0.55, anchor=S)

Button(
    window,
    text="Player DEAL",
    command=PlayerDeal).place(relheight=0.1, relwidth=0.3, relx=0.5, rely=0.9, anchor=S)

Button(
    window,
    text="STAND",
    background="lightblue",
    command=Stand).place(relheight=0.1, relwidth=0.1, relx=0.75, rely=0.9, anchor=S)

Button(
    window,
    text="HINT",
    background="lightblue",
    command=Hint).place(relheight=0.1, relwidth=0.1, relx=0.85, rely=0.9, anchor=S)

window.mainloop()

#________END OF PROGRAM_________

"""
# Example: deal 2 cards to player, then 2 cards to dealer
deal(2, deck, player_hand, player_imgs, player_card_values, cardValue)
deal(2, deck, dealer_hand, dealer_imgs, dealer_card_values, cardValue)

# Later, when the player hits:
deal(1, deck, player_hand, player_imgs, player_card_values, cardValue)
"""

"""
def get_ai_suggestion(player_total: int, dealer_up: int, usable_ace: int) -> str:
    prediction = clf.predict([[player_total, dealer_up, usable_ace]])[0]
    probs = clf.predict_proba([[player_total, dealer_up, usable_ace]])[0]
    confidence = max(probs) * 100
    action = "HIT" if prediction == 1 else "STAND"
    return f"AI suggests: {action} ({confidence:.1f}% confidence)"
"""

"""
def dealer_bust_popup(total):

    popup = Toplevel(window)
    popup.title("BUSTED!")
    popup.geometry("350x150")

    Label(
        popup,
        text=f"Dealer busts with {total}",
        font=("Arial", 18, "bold")
    ).pack(pady=20)

    Button(
        popup,
        text="OK",
        command=popup.destroy
    ).pack()
"""
""" Call `dealer_bust_popup` with
if dealerTotal > 21:
    dealer_bust_popup(dealerTotal)
"""
