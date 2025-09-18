import discord
from final_stand_bot import FSBot
import sqlfunc
import pymysql
import os

# timeout = 10
# connection = pymysql.connect(
# charset="utf8mb4",
# connect_timeout=timeout,
# cursorclass=pymysql.cursors.DictCursor,
# db="defaultdb",
# host="fsdb-final-stand.g.aivencloud.com",
# password="AVNS_KpHg0VfVOgHnMZYkxxZ",
# read_timeout=timeout,
# port=23347,
# user="avnadmin",
# write_timeout=timeout,
# )
  
# try:
#   cursor = connection.cursor()
#   cursor.execute("CREATE TABLE mytest (id INTEGER)")
#   cursor.execute("INSERT INTO mytest (id) VALUES (1), (2)")
#   cursor.execute("SELECT * FROM mytest")
#   print(cursor.fetchall())
# finally:
#   connection.close()
# Connect to the database
# conn = sqlite3.connect('database/coin_database.db')
# cursor = conn.cursor()

# # Execute the SQL command to add 1 to each row's coins
# #cursor.execute("UPDATE player_coins SET coins = coins + 5")

# # Commit the changes

# conn.commit()
# conn.close()


#{1280326642857803858: {':rolling_on_the_floor_laughing:': <Role id=1243360907535585340 name='Valorant'>, ':man_facepalming:': <Role id=1243362245698654269 name='Fortnite'>, ':fork_and_knife_with_plate:': <Role id=1243361081754128395 name='CS'>}}  








#__________________________UNCOMMENT
con=sqlfunc.sqlconnect()
cur=con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS player_coins (player_id varchar(255) PRIMARY KEY, coins INT)")
cur.execute("CREATE TABLE IF NOT EXISTS react_role (message varchar(225) PRIMARY KEY, reaction1 varchar(225), roleid1 varchar(225), role1 varchar(225), reaction2 varchar(225), roleid2 varchar(225), role2 varchar(225),  roleid3 varchar(225), reaction3 varchar(225), role3 varchar(225))")
cur.execute("CREATE TABLE IF NOT EXISTS valorant (discord_id varchar(225) PRIMARY KEY, username varchar(225), tag varchar(225), current_rank varchar(225), peak_rank varchar(225), average_combat_score varchar(225), average_damage_round varchar(225),  kill_death varchar(225), kill_death_assist varchar(225), headshot varchar(225), main_agent varchar(255))")
intents=discord.Intents.all()
client=FSBot(intents=intents)
try:
  token = "MTI0MzM1NjQwODYyODY0MTgwMg.G8ha9D.CvodSBl9xRhb9nsQOj1vxPDAasTA0L86gzpDg0"
  if token == "":
    raise Exception("Please add your token to the Secrets pane.")
  client.run(token)
except discord.HTTPException as e:
    if e.status == 429:
        print(
            "The Discord servers denied the connection for making too many requests"
        )
        print(
            "Get help from https://stackoverflow.com/questions/66724687/in-discord-py-how-to-solve-the-error-for-toomanyrequests"
        )
    else:
        raise e

