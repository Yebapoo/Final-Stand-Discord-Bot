from typing import Literal
from discord.ext import commands
import discord
from discord import app_commands
import random
from final_stand_bot import FSBot
import sqlite3
from sqlfunc import check_if_exists


con = sqlite3.connect("database/coin_database.db")
cur = con.cursor()
#cur.execute("DELETE FROM player_coins WHERE coins = 10")
cur.execute("SELECT * FROM player_coins")
result = cur.fetchall()
print("_______player_coins______")
for i in result:
  print("|   ",i)
print("_________________________")
print("")
# cur.execute("DROP TABLE player_coins")
# cur.execute("CREATE TABLE IF NOT EXISTS player_coins (player_id TEXT, coins INT)")
# # cur.execute("INSERT INTO player_coins VALUES ('1231231212312', 10)")
# cur.execute("SELECT * FROM player_coins WHERE player_id = '695376596508606536'")
# result = cur.fetchall()
# for i in result:
#   print(i)
con.commit()
con.close()






class balance_check_cog(commands.Cog):
    def __init__(self, bot: FSBot):
      self.bot = bot

    @app_commands.command(
      name="balance_check",
      description= "Check your current coin balance",
    )
    @app_commands.describe(
      member="Person you want to check the balance of."
    )
    async def balance_check(self,interaction: discord.Interaction,member:discord.Member=None):      
      con = sqlite3.connect("database/coin_database.db")
      cur = con.cursor()

      cur.execute("SELECT * FROM player_coins")
      result = cur.fetchall()
      print("_______player_coins______")
      for i in result:
        print("|   ",i)
      print("_________________________")
      print("")
      self=False
      msg="Your"
      if (member is None or member.id==interaction.user.id):
        usersID=interaction.user.id
        self=True
        
      else:
        usersID=member.id
        msg=f"{member.mention}"

      # print("Getting balance for user: " + str(usersID))
      # sql_query = "SELECT coins FROM player_coins WHERE player_id = "
      # sql_query += "'" + str(usersID) + "'"
      # balance = cur.execute(sql_query)
      # print("Fetching All")
      # print("Balance: ", balance)
      # print("RowCount: ", cur.rowcount)
      # print(check_if_exists("coin_database.db", "player_coins", "player_id", usersID))
      
      if(check_if_exists(usersID)):
        inform_user =False
        print("Balance found for user: ", usersID)
      else:
        inform_user=True
        print("No balance found for user: ", usersID)
        print("Creating data in table")
        sql_query = "INSERT INTO player_coins (player_id, coins) VALUES ("
        sql_query += str(usersID) + ", '10')"
        cur.execute(sql_query)
      sql_query="SELECT coins FROM player_coins WHERE player_id = "
      sql_query+=str(usersID) 
      cur.execute(sql_query)
      result = cur.fetchone()
      player_balance =result[0]

      #print(player_balance)
      print(player_balance)
      con.commit()
      con.close()
      msg +=" balance is: "+str(player_balance)
      if(inform_user):
        msg=f"{interaction.user.mention}, no balance was found, so one has been created for you.\n\n Your balance is: {str(player_balance)} coins"
      
      await interaction.response.send_message(msg)



async def setup(bot: FSBot) -> None:
  await bot.add_cog(balance_check_cog(bot))