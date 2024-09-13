from final_stand_bot import FSBot
from discord.ext import commands
from discord import app_commands
from typing import Literal
import random


class match_make_cog(commands.Cog):
    def __init__(self, bot: FSBot):
        self._bot = bot

    @app_commands.command(
      name="match_make",
      description= "Matchmake a set of players",
    )
    
    @app_commands.describe(
        p1="Player to add to matchmaking",
        p2="Player to add to matchmaking",
        p3="Player to add to matchmaking",
        p4="Player to add to matchmaking",
        p5="Player to add to matchmaking",
        p6="Player to add to matchmaking",
        p7="Player to add to matchmaking",
        p8="Player to add to matchmaking",
        p9="Player to add to matchmaking",
        p10="Player to add to matchmaking",
        matching_type="How matchmaking should be done"
      )
    
    async def match_make(
        self,
        interaction:discord.Interaction,
        p1:discord.member,
        p2:discord.member,
        p3:discord.member=None,
        p4:discord.member=None,
        p5:discord.member=None,
        p6:discord.member=None,
        p7:discord.member=None,
        p8:discord.member=None,
        p9:discord.member=None,
        p10:discord.member=None,
        matching_type:Literal["Random","Skill"]
    ):
      player=[p1,p2,p3,p4,p5,p6,p7,p8,p9,p10]
      teams=[[],[]]
      for i in range(len(player)):
        if(player[i]==None):
          player.pop(i)
      if(matching_type=="Random"):
        addteam=1
        for i in range(len(player)):
          addteam*=-1
          if(addteam==-1):
            index=0
          else:
            index=addteam
          playerselect=random.randint(0,len(players))
          teams[i].append(player(playerselect))
          player.pop(playerselect)
          msg=""
          for i in range(len(teams)):
            msg+="Team "+i+1+":"
            for a in range(len(teams[i])):
              msg+=teams[i][a].mention+", "
            msg+="\n"
          
          
      await interaction.response.send_message(msg)
      
          
    
async def setup(bot: FSBot) -> None:
    await bot.add_cog(match_make_cog(bot))
