from final_stand_bot import FSBot
import discord
from discord.ext import commands
from discord import app_commands
from typing import Literal
import random
import sqlfunc


class match_make_cog(commands.Cog):
    def __init__(self, bot: FSBot):
      self._bot = bot

    @app_commands.command(
      name="match_make",
      description= "Matchmake a set of players",
    )
    
    @app_commands.describe(
        matching_type="How matchmaking should be done",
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
        
      )
    
    async def match_make(
        self,
        interaction:discord.Interaction,
        matching_type:Literal["Random","Balance"],
        p1:discord.Member,
        p2:discord.Member,
        p3:discord.Member=None,
        p4:discord.Member=None,
        p5:discord.Member=None,
        p6:discord.Member=None,
        p7:discord.Member=None,
        p8:discord.Member=None,
        p9:discord.Member=None,
        p10:discord.Member=None,
        
    ):
      player=[p1,p2,p3,p4,p5,p6,p7,p8,p9,p10]
      allplayers=[]
      teams=[[],[]]
      for i in range(len(player)):
        if(player[i]!=None):
          allplayers.append(player[i])
          #print(allplayers)

      #Random
      if(matching_type=="Random"):
        addteam=1
        for i in range(len(allplayers)):
          addteam*=-1
          if(addteam==-1):
            index=0
          else:
            index=addteam
          playerselect=random.randint(0,len(allplayers)-1)
          teams[index].append(allplayers[playerselect])
          allplayers.pop(playerselect)
          msg=""
          for i in range(len(teams)):
            msg+="Team "
            if(i+1==1):
              msg+=" "
            msg+=str(i+1)+":"
            for a in range(len(teams[i])):
              msg+=teams[i][a].mention+", "
            msg+="\n"
      
      #Balanced V1
      elif(matching_type=="Balance"):
        con=sqlfunc.sqlconnect()
        cur=con.cursor()
        for i in range(len(allplayers)):
          sql_query="SELECT current_rank FROM valorant WHERE discord_id= "+str(player[i])
          cur.execute(sql_query)
          

          
      await interaction.response.send_message(msg)
      
          
    
async def setup(bot: FSBot) -> None:
    await bot.add_cog(match_make_cog(bot))
