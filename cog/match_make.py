from final_stand_bot import FSBot
import discord
from discord.ext import commands
from discord import app_commands
from typing import Literal
import random
import math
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
        matching_type:Literal["Random","Balance Current Rank","Balance Peak Rank"],
        p1:discord.Member,
        p2:discord.Member,
        p3:discord.Member,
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
      msg="Empty"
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
      elif(matching_type=="Balance Current Rank"):
        rankvalue={"Unranked":0,
                 "Iron 1":1,"Iron 2":2,"Iron 3":3,
                 "Bronze 1":4,"Bronze 2":5,"Bronze 3":6,
                 "Silver 1":7,"Silver 2":8,"Silver 3":9,
                 "Gold 1":10,"Gold 2":11,"Gold 3":12,
                 "Platinum 1":13,"Platinum 2":14,"Platinum 3":15,
                 "Diamond 1":16, "Diamond 2":17,"Diamond 3":18,
                 "Ascendant 1":19,"Ascendant 2":20,"Ascendant 3":21,
                 "Immortal 1":22,"Immortal 2":23,"Immortal 3":24,
                 "Radiant":25}
        con=sqlfunc.sqlconnect()
        cur=con.cursor()
        rankvaluelist=[]
        playerorderrank=[]
        playerorder=[]
        for i in range(len(allplayers)):
          sql_query="SELECT current_rank FROM valorant WHERE discord_id= "+str(player[i].id)
          cur.execute(sql_query)
          result=cur.fetchall()[0]["current_rank"]
          print(result)
          conversion=rankvalue[result]
          print(conversion)
          rankvaluelist.append(conversion)
        print(rankvaluelist)
        runtimes=len(rankvaluelist)
        for runs in range(runtimes):
          biggest=-100
          biggestindex=-1
          for i in range(0,len(rankvaluelist)):
            if(rankvaluelist[i]>biggest+2):
              biggest=rankvaluelist[i]
              biggestindex=i
            elif(rankvaluelist[i]>=biggest-2):
              newbig=random.randint(0,1)
              if newbig==1:
                biggest=rankvaluelist[i]
                biggestindex=i
          playerorderrank.append(rankvaluelist[biggestindex])
          rankvaluelist.pop(biggestindex)
          playerorder.append(player[biggestindex])
          player.pop(biggestindex)
        print("Rank:"+str(playerorderrank))
        print("Player:"+str(playerorder))
      
      elif(matching_type=="Balance Peak Rank"):
        rankvalue={"Unranked":0,
                 "Iron 1":1,"Iron 2":2,"Iron 3":3,
                 "Bronze 1":4,"Bronze 2":5,"Bronze 3":6,
                 "Silver 1":7,"Silver 2":8,"Silver 3":9,
                 "Gold 1":10,"Gold 2":11,"Gold 3":12,
                 "Platinum 1":13,"Platinum 2":14,"Platinum 3":15,
                 "Diamond 1":16, "Diamond 2":17,"Diamond 3":18,
                 "Ascendant 1":19,"Ascendant 2":20,"Ascendant 3":21,
                 "Immortal 1":22,"Immortal 2":23,"Immortal 3":24,
                 "Radiant":25}
        con=sqlfunc.sqlconnect()
        cur=con.cursor()
        rankvaluelist=[]
        playerorderrank=[]
        playerorder=[]
        for i in range(len(allplayers)):
          sql_query="SELECT peak_rank FROM valorant WHERE discord_id= "+str(player[i].id)
          cur.execute(sql_query)
          result=cur.fetchall()[0]["peak_rank"]
          print(result)
          conversion=rankvalue[result]
          print(conversion)
          rankvaluelist.append(conversion)
        print(rankvaluelist)
        runtimes=len(rankvaluelist)
        for runs in range(runtimes):
          biggest=-100
          biggestindex=-1
          for i in range(0,len(rankvaluelist)):
            if(rankvaluelist[i]>biggest+2):
              biggest=rankvaluelist[i]
              biggestindex=i
            elif(rankvaluelist[i]>=biggest-2):
              newbig=random.randint(0,1)
              if newbig==1:
                biggest=rankvaluelist[i]
                biggestindex=i
          playerorderrank.append(rankvaluelist[biggestindex])
          rankvaluelist.pop(biggestindex)
          playerorder.append(player[biggestindex])
          player.pop(biggestindex)
        print("Rank:"+str(playerorderrank))
        print("Player:"+str(playerorder))
        sidepotplayer=None
        if len(playerorder)%2==1:
          sidepotplayer=playerorder[math.floor(len(playerorder)/2)]
          playerorder.pop(math.floor(len(playerorder)/2))
          #even amount of players
        if (len(playerorder)/2)%2==1:
          #players per team will be odd
          teams[0].append(playerorder[0])
          teams[0].append(playerorder[len(playerorder)-1])
          playerorder.pop(0)
          playerorder.pop(len(playerorder)-1)
          if (len(playerorder)/2)==5:
            teams[0].append(playerorder[0])
            teams[0].append(playerorder[len(playerorder)-1])
          picker=random.randint(0,1)
          if picker==1:
            picker=len(playerorder)-1
          teams[0].append(playerorder[picker])
          playerorder.pop(picker)
          teams[1]=playerorder
        if sidepotplayer!=None:
          
          print(teams)
          msg=""
          for i in range(len(teams)):
            msg+="Team "
            if(i+1==1):
              msg+=" "
            msg+=str(i+1)+":"
            for a in range(len(teams[i])):
              msg+=teams[i][a].mention+", "
            msg+="\n"
      

          
      await interaction.response.send_message(msg)
      
          
    
async def setup(bot: FSBot) -> None:
    await bot.add_cog(match_make_cog(bot))
