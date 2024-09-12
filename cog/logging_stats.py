from typing import Literal
from discord.ext import commands
import discord
from discord import app_commands
import random
from final_stand_bot import FSBot
import sqlite3
from sqlfunc import check_if_exists_player_stats, update_data


con = sqlite3.connect("database/players_database.db")
cur = con.cursor()
#cur.execute("DELETE FROM player_coins WHERE coins = 10")
cur.execute("SELECT * FROM valorant")
result = cur.fetchall()
print("_______valorant______")
for i in result:
   print("|   ",i)
print("_________________________")
print("")
# cur.execute("DROP TABLE player_coins")
#cur.execute("CREATE TABLE IF NOT EXISTS valorant (discord_id TEXT, username TEXT, tag TEXT, current_rank TEXT, peak_rank TEXT, average_combat_score TEXT, average_damage_round TEXT, kill_death TEXT, kill_death_assist TEXT, headshot TEXT, main_agent TEXT)")
# # cur.execute("INSERT INTO player_coins VALUES (1231231212312, 10)")
# cur.execute("SELECT * FROM player_coins WHERE player_id = 695376596508606536")
# result = cur.fetchall()
# for i in result:
#   print(i)
con.commit()
con.close()






class logging_stats_cog(commands.Cog):
    def __init__(self, bot: FSBot):
      self.bot = bot

    @app_commands.command(
      name="log_stats_valorant",
      description= "Log Valorant stats",
    )
    @app_commands.describe(
      members="The player to log stats of",
      username="In game name(exclude tag)",
      tag="Username tag",
      current_rank="Active player rank",
      peak_rank="All time highest rank",
      average_combat_score="The average combat score of all recent games(ACS)",
      average_damage_round="Average damage dealt per round(ADR)",
      kill_death_ratio="Amount of kills for every death(K/D)",
      kill_death_assist_ratio="Amount of kills and assists for every death(K/D/A)",
      headshot_ratio="Percent of how many shots are headshots(HS%)",
      main_agent="Preffered agent, if none then the most played"
    )
    async def log_valorant(
      self,
      interaction: discord.Interaction,
      members: discord.Member,
      username: str=None,
      tag: str=None,
      current_rank:Literal["Iron 1","Iron 2","Iron 3","Bronze 1","Bronze 2","Bronze 3","Silver 1","Silver 2","Silver 3","Gold 1","Gold 2","Gold 3","Platinum 1","Platinum 2","Platinum 3","Diamond 1","Diamond 2","Diamond 3","Ascendant 1","Ascendant 2","Ascendant 3","Immortal 1","Immortal 2","Immortal 3","Radiant"]=None,
      peak_rank:Literal["Iron 1","Iron 2,","Iron 3","Bronze 1","Bronze 2","Bronze 3","Silver 1","Silver 2","Silver 3","Gold 1","Gold 2","Gold 3","Platinum 1","Platinum 2","Platinum 3","Diamond 1","Diamond 2","Diamond 3","Ascendant 1","Ascendant 2","Ascendant 3","Immortal 1","Immortal 2","Immortal 3","Radiant"]=None,
      average_combat_score: str=None,
      average_damage_round: str=None,
      kill_death_ratio: str=None,
      kill_death_assist_ratio: str=None,
      headshot_ratio:str=None,
      main_agent: Literal["Astra","Breach","Brimstone","Chamber","Clove","Cypher","Deadlock","Fade","Gekko","Harbor","Iso","Jett","KAY/O","Killjoy","Neon","Omen","Phoenix","Raze","Reyna","Sage","Skye","Sova","Viper","Vyse","Yoru"]=None): 
      con = sqlite3.connect("database/players_database.db")
      cur = con.cursor()
     # cur.execute("SELECT ")
      cur.execute("SELECT * FROM valorant")
      result = cur.fetchall()
      print("_______valorant______")
      for i in result:
        print("|   ",i)
      print("_________________________")
      print("")
      person=members
      members=str(members.id)
         
      print(members)
      # usersID=interaction.user.id
      if(check_if_exists_player_stats(members,"valorant")):
         print("EXists")
         print(members)
         update_data(members,"username",username,"valorant")
         update_data(members,"tag",tag,"valorant")
         update_data(members,"current_rank",current_rank,"valorant")
         update_data(members,"peak_rank",peak_rank,"valorant")
         update_data(members,"average_combat_score",average_combat_score,"valorant")
         update_data(members,"average_damage_round",average_damage_round,"valorant")
         update_data(members,"kill_death",kill_death_ratio,"valorant")
         update_data(members,"kill_death_assist",kill_death_assist_ratio,"valorant")
         update_data(members,"headshot",headshot_ratio,"valorant")
         update_data(members,"main_agent",main_agent,"valorant")

      else:
        sqlcmd="INSERT INTO valorant VALUES ("+members+","+username+","+tag+","+current_rank+","+peak_rank+","+average_combat_score+","+average_damage_round+","+kill_death_ratio+","+kill_death_assist_ratio+","+headshot_ratio+","+main_agent+")"
        print(sqlcmd)
        cur.execute(sqlcmd)  
        con.commit()
        con.close()

      await interaction.response.send_message(f"{person.mention}stats have been logged")


async def setup(bot: FSBot) -> None:
  await bot.add_cog(logging_stats_cog(bot))