#V1.0

from typing import Literal
from discord.ext import commands
import discord
from discord import app_commands
import random
from final_stand_bot import FSBot


class dice_game_cog(commands.Cog):
    def __init__(self, bot: FSBot):
        self._bot = bot

    @app_commands.command(
      name="dice_roll",
      description= "Rolls a dice",
    )
    
    @app_commands.describe(
        rolls="How many dice to roll 1-5",
        sides="How many sides all the dice will have",
    )
    
    async def dice_roll(
        self,
        interaction:discord.Interaction,
        rolls: Literal[1,2,3,4,5],
        sides: Literal[4,6,8,10,12,20],
    ):
        diceMSG = ""
        for i in range(0, rolls):
            roll_result=random.randint(1,sides)
            diceMSG+=f"Dice {i+1} rolled a {roll_result}\n"
            #print("Dice", i+1, "rolled a", roll_result)
    
        await interaction.response.send_message(diceMSG)
    
async def setup(bot: FSBot) -> None:
    await bot.add_cog(dice_game_cog(bot))