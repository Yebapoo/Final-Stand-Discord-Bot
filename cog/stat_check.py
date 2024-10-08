import discord
from discord import app_commands
from discord.ext import commands
from final_stand_bot import FSBot
import sqlfunc
from typing import Literal

class val_stat_check_cog(commands.Cog):
    def __init__(self, bot: FSBot):
      self.bot = bot

    @app_commands.command(
      name="val_stat_check",
      description= "Check a players valorant stats",
    )
    @app_commands.describe(
      member="Person you want to check the stats of.",
      stat="The stat you want to check. Default is all."
    )
    async def val_stat_check(
        self,
        interaction: discord.Interaction,
        member:discord.Member=None,
        stat:Literal["current_rank","peak_rank","average_combat_score","average_damage_round","kill_death","kill_death_assist","headshot","main_agent"]="*",):      
      con = sqlfunc.sqlconnect()
      cur = con.cursor()
      cur.execute("CREATE TABLE IF NOT EXISTS valorant (discord_id varchar(225) PRIMARY KEY, username varchar(225), tag varchar(225), current_rank varchar(225), peak_rank varchar(225), average_combat_score varchar(225), average_damage_round varchar(225),  kill_death varchar(225), kill_death_assist varchar(225), headshot varchar(225), main_agent varchar(255))")

      cur.execute("SELECT * FROM valorant")
      result = cur.fetchall()
      #print("_______player_stats______")
      #for i in result:
        #print("|   ",i)
      #print("_________________________")
      #print("")
      self=False
      if (member is None or member.id==interaction.user.id):
        usersID=interaction.user.id
        user_member=interaction.user
        self=True
        
      else:
        usersID=member.id
        user_member=member

      if(sqlfunc.check_if_exists_player_stats(usersID,"valorant")):
        username_query="SELECT username FROM valorant WHERE discord_id= "+str(usersID)
        tag_query="SELECT tag FROM valorant WHERE discord_id= "+str(usersID)
        cur.execute(username_query)
        username_result=cur.fetchall()[0]["username"]
        cur.execute(tag_query)
        tag_result=cur.fetchall()[0]["tag"]
        game_name=username_result+"#"+tag_result
        if(stat!="*"):
          sql_query="SELECT "+stat+" FROM valorant WHERE discord_id= "+str(usersID)
          cur.execute(sql_query)
          result=cur.fetchall()
          desired_stat=result[0][stat]
          undertospacelist=stat.split(r'_')
          statmsg=""
          for i in range(len(undertospacelist)):
            statmsg+=undertospacelist[i]
            if(i+1<=len(undertospacelist)-1):
              statmsg+=" "
          if (statmsg[0]in["a","i","o","e","u"]):
            extra="n "
          else:
            extra=" "
          if("headshot" in statmsg):
            statmsg+=" percent"
            desired_stat+="%"
          if(stat=="current_rank"):
            await interaction.response.send_message(f"{game_name}, is currently {desired_stat}")
          elif(stat=="peak_rank"):
            await interaction.response.send_message(f"{game_name}, has peaked {desired_stat}")
          elif stat=="main_agent":
            await interaction.response.send_message(f"{game_name}'s, main agent is {desired_stat}")
          else:
            await interaction.response.send_message(f"{game_name}, has a{extra}{statmsg} of {desired_stat}")
        else:
          statlist=[["current_rank",""],["peak_rank",""],["average_combat_score",""],["average_damage_round",""],["kill_death",""],["kill_death_assist",""],["headshot",""],["main_agent",""]]
          for i in range(len(statlist)):
            sql_query="SELECT "+statlist[i][0]+" FROM valorant WHERE discord_id="+str(usersID)
            cur.execute(sql_query)
            statlist[i][1]=cur.fetchall()[0][statlist[i][0]]
          onesizechar=[' ','.','1',':',"l"]
          msg=f"__{game_name}__"
          cur_rank=f"\nCurrent Rank: {statlist[0][1]}   "
          cur_rank_size=len(cur_rank)
          cur_rank_size-=2
          cur_rank_size-=cur_rank.count(onesizechar[0])
          cur_rank_size-=cur_rank.count(onesizechar[1])
          cur_rank_size-=cur_rank.count(onesizechar[2])
          cur_rank_size-=cur_rank.count(onesizechar[3])
          cur_rank_size-=cur_rank.count(onesizechar[4])
          cur_rank_size*=2
          cur_rank_size+=cur_rank.count(onesizechar[0])
          cur_rank_size+=cur_rank.count(onesizechar[1])
          cur_rank_size+=cur_rank.count(onesizechar[2])
          cur_rank_size+=cur_rank.count(onesizechar[3])
          cur_rank_size+=cur_rank.count(onesizechar[4])
          #cur_rank_size=2(len(cur_rank)-2-cur_rank.count(" "))+cur_rank.count(" ")
          #print(cur_rank_size)
          msg+=cur_rank
          msg+=f"|   Peak Rank: {statlist[1][1]}"
          acs=f"\nACS: {statlist[2][1]}"
          acs_size=len(acs)
          acs_size-=acs.count(onesizechar[0])
          acs_size-=acs.count(onesizechar[1])
          acs_size-=acs.count(onesizechar[2])
          acs_size-=acs.count(onesizechar[3])
          acs_size-=acs.count(onesizechar[4])
          acs_size*=2
          acs_size+=acs.count(onesizechar[0])
          acs_size+=acs.count(onesizechar[1])
          acs_size+=acs.count(onesizechar[2])
          acs_size+=acs.count(onesizechar[4])
          acs_size+=acs.count(onesizechar[3])-5
          #print(cur_rank_size-acs_size)
          for i in range(cur_rank_size-acs_size):
            acs+=" "
          msg+=acs
          msg+=f"|   ADR:{statlist[3][1]}"
          kd=f"\nK/D: {statlist[4][1]}"
          kd_size=len(kd)
          kd_size-=kd.count(onesizechar[0])
          kd_size-=kd.count(onesizechar[1])
          kd_size-=kd.count(onesizechar[2])
          kd_size-=kd.count(onesizechar[3])
          kd_size-=kd.count(onesizechar[4])
          kd_size*=2
          kd_size+=kd.count(onesizechar[0])
          kd_size+=kd.count(onesizechar[1])
          kd_size+=kd.count(onesizechar[2])
          kd_size+=kd.count(onesizechar[4])
          kd_size+=kd.count(onesizechar[3])-6
          #print(cur_rank_size-kd_size)
          for i in range(cur_rank_size-kd_size):
            kd+=" "
          msg+=kd
          msg+=f"|   K/D/A: {statlist[5][1]}"
          hs=f"\nHeadshot%: {statlist[6][1]}%"
          hs_size=len(hs)
          hs_size-=hs.count(onesizechar[0])
          hs_size-=hs.count(onesizechar[1])
          hs_size-=hs.count(onesizechar[2])
          hs_size-=hs.count(onesizechar[3])
          hs_size-=hs.count(onesizechar[4])
          hs_size-=hs.count('%')
          hs_size*=2
          hs_size+=hs.count('%')*3
          hs_size+=hs.count(onesizechar[0])
          hs_size+=hs.count(onesizechar[1])
          hs_size+=hs.count(onesizechar[2])
          hs_size+=hs.count(onesizechar[4])
          hs_size+=hs.count(onesizechar[3])-4
          #print(cur_rank_size-hs_size)
          for i in range(cur_rank_size-hs_size):
            hs+=" "
          msg+=hs
          msg+=f"|   Main: {statlist[7][1]}"
          await interaction.response.send_message(msg)
      else:
        await interaction.response.send_message(f"{user_member.mention}, does not have their stats logged yet, have them reach out to a staff member to get their stats logged.")
          
async def setup(bot:FSBot)-> None:
  await bot.add_cog(val_stat_check_cog(bot))