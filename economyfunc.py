async def valid_bet(bet,channel):
  if bet < 1:
    await channel.response.send_message("Invalid bet amount. Please enter a bet of at least 1 coin.",ephemeral=True)
    return False
  else:
    return True