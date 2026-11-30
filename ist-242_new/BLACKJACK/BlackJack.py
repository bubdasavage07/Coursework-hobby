#Blackjack for education, version: 20261119
import random
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import ImageTk, Image
import os

#create a deck loop (array list) to remove duplicates
#create a common function for appending player's cards
    ## basically creating the player's hand of cards.

Xpos = 100
deck = [] #deck of cards, each card has an assigned integer number
playerHand = [] # Cards in players hand
dealerHand = [] # Cards in Dealers hands
playerImg = [] #visual of players cards
dealerImg = [] #visual of dealers cards
cardcounter = 2
cardcounterD = 2
cv = 0
dealerCardValues = [] # Number value of the dealers cards, in order
playerCardValues = [] # Number value of the players card, in order
playerTotal = 0
dealerTotal = 0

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
    return ("Number of cards left: ", len(deck))

#Create a 52 card deck of integers
def createDeckofCards(): 
    for i in range(1, 53):
        deck.append(i)
    #print(deck)


#general deal function (# of cards desired, to which hand)
def Deal(dealCount, hand, img, values):
    for i in range(dealCount):
        selectedCardInt = random.randrange(len(deck))
        card = deck.pop(selectedCardInt)
        hand.append(card)
        img.append(NewCard(card, values))
        
'''
def randomize():
    rand = random.randint(0, 52)
    ifzero = random.randint(0, 52)
    if rand == 0:
        rand = (rand + ifzero + 1)/2
    return int(rand)
'''

#use the card's int value to assign its proper image
def NewCard(x, values):
    image_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        'CardDeckSmall',
        str(x) + '.png'
    )
    cardImage = ImageTk.PhotoImage(Image.open(image_path))
    values.append(cardValue[x - 1])
    return cardImage

def NewDeal():
    global Xpos
    global playerImg, dealerImg
    global dealerCardValues, playerCardValues
            
    dealer1 = Label(window, image=dealerImg[0]).place(anchor='n',x=100, y=150)
    dealer2 = Label(window, image=dealerImg[1]).place(anchor='n',x=175, y=150)
    print("Dealer card values: ", dealerCardValues)
    
    player1 = Label(window, image=playerImg[0]).place(anchor='n', x=Xpos, y=340)
    Xpos = Xpos + 75
    player2 = Label(window, image=playerImg[1]).place(anchor='n', x=Xpos, y=340)
    print("Player card values: ", playerCardValues)

def UpdateTotals():
    """Update the running totals after either hand receives a card."""
    global playerTotal, dealerTotal
    playerTotal = sum(playerCardValues)
    dealerTotal = sum(dealerCardValues)
    print("Player total:", playerTotal, "Dealer total:", dealerTotal)

def PlayerDeal():
    global Xpos, playerHand, playerImg, cardcounter
    Xpos = Xpos + 75
    Deal(1, playerHand, playerImg, playerCardValues)
    Label(window, image=playerImg[cardcounter]).place(anchor='n', x=Xpos, y=340)
    Label(window, text=countDeck()).place(relx=0.7, rely=0.85, anchor=SW)
    cardcounter += 1
    print("Player selected to add cards: ", playerCardValues)
    UpdateTotals()
    if playerTotal > 21:
        messagebox.showwarning("BUSTED!!", "Your message here", parent=window, detail="Extra text")
        #messagebox.showinfo(title="Window Title", message="Your message here", **options)

def DealerDeal():
    """Deal one additional card to the dealer and display its running hand."""
    global dealerHand, dealerImg, cardcounterD
    Deal(1, dealerHand, dealerImg, dealerCardValues)
    dealerXpos = 100 + (75 * cardcounterD)
    Label(window, image=dealerImg[cardcounterD]).place(anchor='n', x=dealerXpos, y=150)
    Label(window, text=countDeck()).place(relx=0.7, rely=0.85, anchor=SW)
    cardcounterD += 1
    UpdateTotals()
    print("Dealer selected to add cards: ", dealerCardValues)
    if dealerTotal > 21:
        # Dealer notices use an information box, distinct from the player's warning.
        messagebox.showinfo("Dealer BUSTED!!", "The dealer went over 21.", parent=window)

# def CompareTotals():
#     """Compare both current blackjack totals and report the outcome."""
#     UpdateTotals()
#     if playerTotal > 21:
#         result = "Player busts. Dealer wins."
#     elif dealerTotal > 21:
#         result = "Dealer busts. Player wins!"
#     elif playerTotal > dealerTotal:
#         result = "Player wins!"
#     elif dealerTotal > playerTotal:
#         result = "Dealer wins."
#     else:
#         result = "Push: the hands are tied."
#
#     messagebox.showinfo(
#         "Compare Hands",
#         f"Player total: {playerTotal}\nDealer total: {dealerTotal}\n\n{result}",
#         parent=window)
    
'''--------------------------------------
  **NOTES:
  Array List to create cards instead of cardImage1,2,3,etc
  Code the DEAL button to add more cards to the player's screen.
  Better screen design
  Assign values to the card deck for scoring  
'''
#-------PROGRAM START-------------------
window = Tk() #constructor
window.title("Black Jack game")
window.geometry('850x600')
window.configure(background = "green")
createDeckofCards()

#frm = ttk.Frame(window, padding=50)
#frm.grid(column=2, row=2)
Label(window, text="BLACK JACK").place(relx=0.5, anchor=N)

Label(window, text="Dealer:").place(relx=0.1, rely=0.2, anchor=NW)
Deal(2, dealerHand, dealerImg, dealerCardValues)
#print(dealerHand)

Label(window, text="Player:").place(relx=0.1, rely=0.55, anchor=SW)
Deal(2, playerHand, playerImg, playerCardValues)
#print(playerHand)
NewDeal()
UpdateTotals()

Label(window, text=countDeck()).place(relx=0.7, rely=0.85, anchor=SW)

Button(
    window,
    text="DEAL TO PLAYER",
    command=PlayerDeal).place(relheight=0.1, relwidth=0.25, relx=0.2, rely=0.9, anchor=S)

Button(
    window,
    text="DEAL TO DEALER",
    command=DealerDeal).place(relheight=0.1, relwidth=0.25, relx=0.5, rely=0.9, anchor=S)

# Button(
#     window,
#     text="COMPARE HANDS",
#     command=CompareTotals).place(relheight=0.1, relwidth=0.25, relx=0.8, rely=0.9, anchor=S)

window.mainloop()


"""
def get_ai_suggestion(player_total: int, dealer_up: int, usable_ace: int) -> str:
    prediction = clf.predict([[player_total, dealer_up, usable_ace]])[0]
    probs = clf.predict_proba([[player_total, dealer_up, usable_ace]])[0]
    confidence = max(probs) * 100
    action = "HIT" if prediction == 1 else "STAND"
    return f"AI suggests: {action} ({confidence:.1f}% confidence)"
"""
