import sqlite3
import discord
import pymysql
def sqlconnect():
  timeout = 10
  connection = pymysql.connect(
  charset="utf8mb4",
  connect_timeout=timeout,
  cursorclass=pymysql.cursors.DictCursor,
  db="defaultdb",
  host="fsdb-final-stand-final-stand.f.aivencloud.com",
  password="AVNS_89-hk67LN415vA3b3PW",
  read_timeout=timeout,
  port=23347,
  user="avnadmin",
  write_timeout=timeout,
  )

  return(connection)

rolemsgBIG=[]
def update_balance(new_balance, player_id):
  con = sqlconnect()
  cur = con.cursor()
  cur.execute(f"UPDATE player_coins SET coins = {new_balance} WHERE player_id = {player_id}")
  con.commit()
  con.close()

def check_if_exists(player_id):
  # Connect to the database
  conn = sqlconnect()
  cursor = conn.cursor()

  # Prepare the SQL query
  query = f"SELECT * FROM player_coins WHERE player_id = '{player_id}'"
  # print("Query: ",query)
  # print("query: ","SELECT * FROM player_coins WHERE player_id = '695376596508606536'")

  # Execute the query with the search query as a parameter
  cursor.execute(query)
  # TESTING
  # print("Query in check_if_exists: ", query)
  # print("Player_id: ", player_id)

  # Fetch the result
  result = cursor.fetchall()

  # Close the connection
  conn.close()
  print(len(result))
  # Return True if the row exists, otherwise False
  if len(result) == 0:
    return False
  else:
    return True

def valid_bet(player_id,bet,channel):
  con = sqlconnect()
  cur = con.cursor()
  cur.execute(f"SELECT coins FROM player_coins WHERE player_id = {player_id}")
  result = cur.fetchone()[0]
  con.close()
  if bet > result:
    channel.response.send_message(f"You don't have enough coins to bet that much, you only have {result} coins", ephemeral=True)
    
    return False
  else:
    return result

def check_if_exists_player_stats(player_id,table:str):
  # Connect to the database
  conn = sqlconnect()
  cursor = conn.cursor()

  # Prepare the SQL query
  query = f"SELECT * FROM {table} WHERE discord_id = '{player_id}'"
  # print("Query: ",query)
  # print("query: ","SELECT * FROM player_coins WHERE player_id = '695376596508606536'")

  # Execute the query with the search query as a parameter
  cursor.execute(query)
  # TESTING
  # print("Query in check_if_exists: ", query)
  # print("Player_id: ", player_id)

  # Fetch the result
  result = cursor.fetchall()

  # Close the connection
  conn.close()
  #print(len(result))
  # Return True if the row exists, otherwise False
  if len(result) == 0:
    return False
  else:
    return True
  
def update_data(req,collum,data,table):
  if(data==None):
    print("Skip")
    return
  con=sqlconnect()
  cur=con.cursor()
  query=f"UPDATE {table} SET {collum}='{data}' WHERE discord_id='{req}'"
  print(query)
  cur.execute(query)
  print(query+" ran")
  con.commit()
  con.close()

def check_if_exists_role_msg(message_id):
  # Connect to the database
  conn = sqlconnect()
  cursor = conn.cursor()

  # Prepare the SQL query
  query = f"SELECT * FROM 'react_role' WHERE message = '{message_id}'"
  # print("Query: ",query)
  # print("query: ","SELECT * FROM player_coins WHERE player_id = '695376596508606536'")

  # Execute the query with the search query as a parameter
  cursor.execute(query)
  # TESTING
  # print("Query in check_if_exists: ", query)
  # print("Player_id: ", player_id)

  # Fetch the result
  result = cursor.fetchall()

  # Close the connection
  conn.close()
  #print(len(result))
  # Return True if the row exists, otherwise False
  if len(result) == 0:
    return False
  else:
    return True
def load_role_reacts():
  conn = sqlconnect()
  cursor=conn.cursor()
  cursor.execute("SELECT * FROM react_role")
  result = cursor.fetchall()
  print("_______role_react______")
  for i in result:
    print("|   ",i)
    #rolemsg=i.split(',')
    rolemsgBIG.append(i)
  conn.commit()
  conn.close()