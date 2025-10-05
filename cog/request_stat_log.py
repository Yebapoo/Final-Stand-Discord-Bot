#V1.1

from final_stand_bot import FSBot
from typing import Literal
import discord
from discord.ext import commands
from discord import app_commands


class request_log_cog(commands.Cog):
    def __init__(self, bot: FSBot):
        self._bot = bot

    @app_commands.command(
      name="request_stat_log",
      description= "Send a log stat request",
    )
    
    @app_commands.describe(
        username="Username in the game you want to log. For games like Valorant, add tag.",
        game="Game you want to have logged",
        log_type="If you are updating or add stats",
    )
    
    async def request_log(
        self,
        interaction:discord.Interaction,
        username: str,
        game:Literal["Valorant"],
        log_type:Literal["New Stats","Updating Stats"],
    ):
        request_channels=self._bot.get_channel(1283655923021385758)
        usernamesplit=username.split('#')
        await interaction.response.send_message(
                "Your request has succesfully been submitted!", ephemeral=True)
        await request_channels.send(f"{interaction.user.mention}, has submitted a stat log request!\nUsername: {username}\nGame: {game}\nLog Type: {log_type}\nAutomated Link: https://tracker.gg/{game.lower()}/profile/riot/{usernamesplit[0][0].upper()}{usernamesplit[0][1:len(usernamesplit[0])]}%23{usernamesplit[1]}/overview")

class response_log_cog(commands.Cog):
    def __init__(self,bot:FSBot):
        self._bot=bot
    @app_commands.command(
        name="log_response",
        description="Send an update to the member about their stats"
    )
    @app_commands.describe(
        member="The member to notify",
        access="If they have their tracker.gg set up",
        comments="Comments to add"
    )
    async def log_response(
        self,
        interaction:discord.Interaction,
        member:discord.Member,
        access:bool,
        comments:str=None
    ):
        await interaction.response.send_message("Member has been notified")
        await member.send("Your logging stat request has been approved")




async def setup(bot: FSBot) -> None:
    await bot.add_cog(request_log_cog(bot)) 
    await bot.add_cog(response_log_cog(bot))