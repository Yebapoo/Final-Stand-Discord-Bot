import discord
from final_stand_bot import FSBot
import sqlfunc
import pymysql
import os
import pathlib



# If you keep a local .env for development, load it here. In production (Railway) environment variables
# provided by the platform will take precedence over values in .env.
try:
  from dotenv import load_dotenv
  dot_env_path = pathlib.Path(__file__).parent / ".env"
  if dot_env_path.exists():
    load_dotenv(dot_env_path)
except Exception:
  # dotenv is optional; if it's not installed we still read real environment variables
  pass

intents = discord.Intents.all()
client = FSBot(intents=intents)

# Read the bot token from the environment. This avoids committing secrets to source.
token = os.environ.get("DISCORD_BOT_TOKEN")
if not token:
  raise RuntimeError("DISCORD_BOT_TOKEN is not set in the environment. Please set it before running the bot.")# Initialize database tables (safe to run repeatedly)
con = sqlfunc.sqlconnect()
try:
  with con.cursor() as cur:
    cur.execute("CREATE TABLE IF NOT EXISTS player_coins (player_id varchar(255) PRIMARY KEY, coins INT)")
    cur.execute("CREATE TABLE IF NOT EXISTS react_role (message varchar(225) PRIMARY KEY, reaction1 varchar(225), roleid1 varchar(225), role1 varchar(225), reaction2 varchar(225), roleid2 varchar(225), role2 varchar(225),  roleid3 varchar(225), reaction3 varchar(225), role3 varchar(225))")
    cur.execute("CREATE TABLE IF NOT EXISTS valorant (discord_id varchar(225) PRIMARY KEY, username varchar(225), tag varchar(225), current_rank varchar(225), peak_rank varchar(225), average_combat_score varchar(225), average_damage_round varchar(225),  kill_death varchar(225), kill_death_assist varchar(225), headshot varchar(225), main_agent varchar(255))")
  con.commit()
finally:
  con.close()

# Start the bot
try:
  client.run(token)
except discord.HTTPException as e:
  if getattr(e, "status", None) == 429:
    print("The Discord servers denied the connection for making too many requests")
    print("Get help: https://stackoverflow.com/questions/66724687/in-discord-py-how-to-solve-the-error-for-toomanyrequests")
  else:
    raise

