import discord
from discord.ext import commands
import sqlfunc


class FSBot(commands.Bot):
  def __init__(self,intents: discord.Intents):
    super(commands.Bot, self).__init__(command_prefix="/",intents=intents)

  async def on_ready(self):
    sqlfunc.load_role_reacts()
    setstatus= discord.CustomActivity("Prepping for Battle")
    await self.change_presence(activity=setstatus)
    await self.tree.sync()
    
  
  async def setup_hook(self):
    #await self.load_extension("final_stand_bot.minigame_dic")
    await self.load_extension("cog.react_role")
    await self.load_extension("cog.dice_roll")
    await self.load_extension("cog.economy.blackjack")
    await self.load_extension("cog.economy.balance_check")
    await self.load_extension("cog.economy.coin_flip")
    await self.load_extension("cog.logging_stats")
    await self.load_extension("cog.stat_check")
    await self.load_extension("cog.request_stat_log")
    await self.load_extension("cog.match_make")
    await self.load_extension("cog.verify")
    await self.load_extension("cog.moderation")