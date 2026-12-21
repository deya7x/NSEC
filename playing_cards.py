import streamlit as st
import random

st.set_page_config(layout="wide")

class Deck:

    def __init__(self):

        suits = ["♥️", "♦️", "♣️", "♠️"]
        ranks = [
            "A", "2", "3", "4", "5", "6", "7",
            "8", "9", "10", "J", "Q", "K"
        ]

        # Create all 52 cards
        self.cards = []

        for suit in suits:
            for rank in ranks:
                self.cards.append(rank + suit)

    # Shuffle the deck
    def shuffle(self):
        random.shuffle(self.cards)

    # Deal cards
    def deal(self, number=1):

        if number > len(self.cards):
            raise ValueError("Not enough cards remaining!")

        if number < 1:
            raise ValueError("Number of cards must be positive!")

        dealt_cards = []

        for i in range(number):
            dealt_cards.append(self.cards.pop())

        return dealt_cards

deck = Deck()
st.write(deck.cards)
deck.shuffle()
st.write(deck.cards)
player1 = deck.deal(13)
player2 = deck.deal(13)
player3 = deck.deal(13)
player4 = deck.deal(13)


cols = st.columns(4, border=True)
cols[0].write("Player 1")
cols[0].write(player1)
cols[1].write("Player 2")
cols[1].write(player2)
cols[2].write("Player 3")
cols[2].write(player3)
cols[3].write("Player 4")
cols[3].write(player4)
