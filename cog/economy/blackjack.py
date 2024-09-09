from discord.ext import commands
import discord
from discord import app_commands
import random
from final_stand_bot import FSBot
import sqlite3
import sqlfunc
import economyfunc

def deck():
    return[2, 2, 2, 2,#2s
       3, 3, 3, 3,#3s
       4, 4, 4, 4,#4s
       5, 5, 5, 5,#5s
       6, 6, 6, 6,#6s
       7, 7, 7, 7,#7s
       8, 8, 8, 8,#8s
       9, 9, 9, 9,#9s
      10,10,10,10,#10s
      10,10,10,10,#Jacks
      10,10,10,10,#Queens
      10,10,10,10,#Kings
      11,11,11,11]#Aces
class BlackjackView(discord.ui.View):
    def __init__(self, start_interaction:discord.Interaction, bet, balance,activedeck):
        super().__init__()
        self.activedeck=activedeck
        self.start_interaction = start_interaction.user
        self.bet = bet
        self.balance = balance
        self.dealer_hand = self.draw_hand(self.activedeck)
        self.player_hand = self.draw_hand(self.activedeck)

    def draw_hand(self, activedeck):
        
        self.activedeck=activedeck
        #print(self.activedeck,"Card Count:",len(self.activedeck))
        index1=random.randint(0, len(activedeck)-1)
        index2=random.randint(0, len(activedeck)-1)
        card1=self.activedeck[index1]
        card2=self.activedeck[index2]
        self.activedeck.pop(index1)
        self.activedeck.pop(index2)
        
        
        return[card1, card2]

    def hand_value(self, hand):
        return sum(hand)

    @discord.ui.button(label="Hit", style=discord.ButtonStyle.green)
    async def hit(self, interaction: discord.Interaction, button: discord.ui.Button):
        if(self.start_interaction!=interaction.user):
            return
        #print("Activedeck after hit: ",self.activedeck)
        #print("Activedeck size after hit",len(self.activedeck))
        self.player_hand.append(self.activedeck[random.randint(0, len(self.activedeck))])
        player_value = self.hand_value(self.player_hand)

        if player_value > 21:
            if 11 in self.player_hand:
                ace_index=self.player_hand[self.player_hand.index(11)]
                self.player_hand[ace_index]=1
                player_value = self.hand_value(self.player_hand)
            else:
                await interaction.response.edit_message(content=f"You busted with {player_value}! You lost {self.bet} coins.", view=None)
                sqlfunc.update_balance(self.balance - self.bet,interaction.user.id)
        elif player_value==21:
            await interaction.response.edit_message(content=f"You hit black jack with {player_value} points! You won {self.bet} coins.", view=None)
            sqlfunc.update_balance(self.balance + self.bet, interaction.user.id)
        else:
            value_msg=f"Your hand: {self.player_hand} (value: {player_value}"
            if 11 in self.player_hand:
                value_msg+=f", or {player_value-10}"
            value_msg+=f")\nDealer's hand: {self.dealer_hand[0]} and ?"
            if 11 in self.dealer_hand:
                value_msg+=", or 1 and ?"
            await interaction.response.edit_message(content=value_msg, view=self)

    @discord.ui.button(label="Stand", style=discord.ButtonStyle.blurple)
    async def stand(self, interaction: discord.Interaction, button: discord.ui.Button):
        if(self.start_interaction!=interaction.user):
            return
        player_value = self.hand_value(self.player_hand)
        dealer_value = self.hand_value(self.dealer_hand)
        

        while dealer_value <= 17:
            self.dealer_hand.append(self.activedeck[random.randint(0, len(self.activedeck))])
            dealer_value = self.hand_value(self.dealer_hand)

        if dealer_value > 21 or player_value > dealer_value:
            await interaction.response.edit_message(content=f"You won! Your hand: {self.player_hand} (value: {player_value})\nDealer's hand: {self.dealer_hand} (value: {dealer_value}). You won {self.bet} coins.", view=None)
            sqlfunc.update_balance(self.balance + self.bet,interaction.user.id)
        else:
            await interaction.response.edit_message(content=f"You lost! Your hand: {self.player_hand} (value: {player_value})\nDealer's hand: {self.dealer_hand} (value: {dealer_value}). You lost {self.bet} coins.", view=None)
            sqlfunc.update_balance(self.balance - self.bet,interaction.user.id)

    

class BlackjackCog(commands.Cog):
    def __init__(self, bot: FSBot):
        self.bot = bot

    @app_commands.command(name="blackjack", description="Simple game of blackjack")
    @app_commands.describe(bet="How many coins to bet\n Default is 1")
    async def black_jack(self, interaction: discord.Interaction, bet: int = 1):
        activedeck=deck()
        if await economyfunc.valid_bet(bet,interaction):
            if sqlfunc.check_if_exists(interaction.user.id):
                result=sqlfunc.valid_bet(interaction.user.id,bet,interaction)
                if result!=False:
                    view = BlackjackView(interaction, bet, result,activedeck)
                    await interaction.response.send_message(f"Your hand: {view.player_hand} (value: {sum(view.player_hand)})\nDealer's hand: {view.dealer_hand[0]} and ?", view=view)
            else:
                await interaction.response.send_message("You don't have an account yet, please create an account with /balance_check", ephemeral=True)

async def setup(bot: FSBot):
    await bot.add_cog(BlackjackCog(bot))