#V1.2

from typing import Literal
from discord.ext import commands
import discord
from discord import app_commands
import random
from final_stand_bot import FSBot
import sqlfunc
import economyfunc

class coin_flip(commands.Cog):
    def __init__(self, bot: FSBot):
        self._bot = bot

    @app_commands.command(
      name="coin_flip",
      description= "Flips a coin",
    )
    
    @app_commands.describe(
        face="Heads or Tails",
        gamble="Gamble?",
        amount="(Only if gamble is True) Amount to gamble"
    )
    
    async def flip_coin(
        self,
        interaction:discord.Interaction,
        face: Literal["Heads","Tails"],
        gamble: bool=False,
        amount: int=0
    ):
        coin_int_value=random.randint(1,2)
        if coin_int_value==1:
            coin_face_value="Heads"
        else:
            coin_face_value="Tails"
        #print("Dice", i+1, "rolled a", roll_result)
        coin_flip_message=coin_face_value+" were flipped"
        if gamble==True:
            if amount<=0:
                amount=1
            empheral_act=False
            if await economyfunc.valid_bet(amount,interaction):
                if sqlfunc.check_if_exists(interaction.user.id):
                    result= sqlfunc.valid_bet(interaction.user.id,amount,interaction)
                    if result!=False:
                        coin_flip_message+="\nYou "
                        if face==coin_face_value:
                            new_balance=result+amount
                            coin_flip_message+="won "
                        else:
                            new_balance=result-amount
                            coin_flip_message+="loss "
                        sqlfunc.update_balance(new_balance,interaction.user.id)
                        coin_flip_message+=f"{amount} coins!"
                else:
                    coin_flip_message= "You don't have an account yet, please create an account with /balance_check"
                    empheral_act=True
                await interaction.response.send_message(coin_flip_message,ephemeral=empheral_act)
        else:
            await interaction.response.send_message(coin_flip_message)
    
async def setup(bot: FSBot) -> None:
    await bot.add_cog(coin_flip(bot))