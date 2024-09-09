import discord
from final_stand_bot import FSBot
import sqlite3

# Connect to the database
# conn = sqlite3.connect('database/coin_database.db')
# cursor = conn.cursor()

# # Execute the SQL command to add 1 to each row's coins
# #cursor.execute("UPDATE player_coins SET coins = coins + 5")

# # Commit the changes

# conn.commit()
# conn.close()


#{1280326642857803858: {':rolling_on_the_floor_laughing:': <Role id=1243360907535585340 name='Valorant'>, ':man_facepalming:': <Role id=1243362245698654269 name='Fortnite'>, ':fork_and_knife_with_plate:': <Role id=1243361081754128395 name='CS'>}}  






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

