#V1.1

from final_stand_bot import FSBot
from typing import Literal
import discord
from discord.ext import commands
from discord import app_commands


class verify_cog(commands.Cog):
    def __init__(self, bot: FSBot):
        self._bot = bot

    @app_commands.command(
      name="verify",
      description= "Get verified ",
    )
    
    @app_commands.describe(
        first_name="First Name",
        last_name="Last Name",
    )
    
    async def verify(
        self,
        interaction:discord.Interaction,
        first_name:str,
        last_name:str
    ):
        verify_channels=self._bot.get_channel(1284024836997517373)
        
        await interaction.response.send_message(
                "Your request has succesfully been submitted!", ephemeral=True)
        await verify_channels.send(f"{interaction.user.mention}, has submitted a verification request!\nFirst name: {first_name}\nLast Name: {last_name}",reason="Member has requested verification")

class response_verify_cog(commands.Cog):
    def __init__(self,bot:FSBot):
        self._bot=bot
    @app_commands.command(
        name="verify_member",
        description="Lets the member know they have been verified!"
    )
    @app_commands.describe(
        member="The member to notify",
        new_name="What to rename the member to",
    )
    async def verify_response(
        self,
        interaction:discord.Interaction,
        member:discord.Member,
        new_name:str,
    ):
        await interaction.response.send_message(f"{member.mention} has been verified")
        await member.send("You have been verified!\nWelcome to Final Stand eSports")
        await member.add_roles(interaction.guild.get_role(1275683807063965737), reason="Member has been verified")
        await member.edit(nick=new_name, reason="Member has been verified")




async def setup(bot: FSBot) -> None:
    await bot.add_cog(verify_cog(bot)) 
    await bot.add_cog(response_verify_cog(bot))