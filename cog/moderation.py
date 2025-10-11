#V1.2

from final_stand_bot import FSBot
from discord.ext import commands
from discord import app_commands
import discord


#-----------------------------------------------------BAN COMMAND------------------------------------------------------
class moderation_ban_cog(commands.Cog):
    def __init__(self, bot: FSBot):
        self._bot = bot

    @app_commands.command(
      name="ban",
      description= "Ban a user from the server",
    )
    
    @app_commands.describe(
        user="User to ban",
        reason="Reason for the ban",
        messaage_delete_seconds="Number of seconds to delete messages for (Max is 604800 which is equal to 7 days)",
    )
    
    async def ban(
        self,
        interaction:discord.Interaction,
        user:discord.User,
        reason:str="No reason provided",
        messaage_delete_seconds: int = 0, 
    ):
        reason+= f", contact {interaction.user} for more info"
        if not interaction.user.guild_permissions.ban_users:
            await interaction.response.send_message("You do not have permission to ban users.", ephemeral=True)
            return
        guild=interaction.guild
        target_user=guild.get_user(user.id)

    #Banning qualification checkers
        if user.id == interaction.user.id:
            await interaction.response.send_message("You can't ban yourself.", ephemeral=True)
            return
        if user.id == self.bot.user.id:
            await interaction.response.send_message("You can't ban me.", ephemeral=True)
            return
        if target_user == guild.owner:
            await interaction.response.send_message(f"You can't ban the almighty {guild.owner}.", ephemeral=True)
            return
        if target_user.top_role >= interaction.user.top_role:
            await interaction.response.send_message("You can't ban a user with an equal or higher role than you.", ephemeral=True)
            return
        
        #Message the user being banned
        try:
            await user.send(f"You have been banned from **{guild.name}**.\nReason: {reason}")
        except discord.Forbidden:
            pass

        #Ban the user
            await guild.ban(user=user, reason=reason, delete_message_seconds=messaage_delete_seconds)

        #Result messages
        #Error messages
        except discord.Forbidden:
            await interaction.response.send_message("I do not have permission to ban this user.", ephemeral=True)
            return
        except Exception as e:
            await interaction.response.send_message(f"An error occurred while trying to ban the user: {user}.\n{e}", ephemeral=True)
            return
        
        #Success message
        embed=discord.Embed(title="User Banned", color=discord.Color.red(),timestamp=interaction.created_at)
        embed.add_field(name="User", value=f"{user} (ID: {user.id})", inline=False)
        embed.add_field(name="Banned by", value=f"{interaction.user} (ID: {interaction.user.id})", inline=False)
        embed.add_field(name="Reason", value=reason, inline=False)
        embed.set_footer(text=f"User ID: {user.id}")

        await interaction.response.send_message(embed=embed)
#--------------------------------------------------END OF BAN COMMAND--------------------------------------------------

#----------------------------------------------------UNBAN COMMAND-----------------------------------------------------
class moderation_unban_cog(commands.Cog):
    def __init__(self, bot: FSBot):
        self._bot = bot
    @app_commands.command(
      name="unban",
      description= "Unban a banned user from the server",
    )
    
    @app_commands.describe(
        user_id="The ID of the user to unban",
    )
    
    async def unban(
        self,
        interaction:discord.Interaction,
        user_id: str,
        reason: str = "No reason provided"
    ):
        if not interaction.user.guild_permissions.ban_members:
            await interaction.response.send_message("You do not have permission to unban users.", ephemeral=True)
            return

        guild = interaction.guild

        try:
            user = await self._bot.fetch_user(int(user_id))
        except Exception:
            await interaction.response.send_message("Invalid user ID.", ephemeral=True)
            return

        try:
            await guild.unban(user, reason=f"{reason} (by {interaction.user})")
        except discord.NotFound:
            await interaction.response.send_message("That user isn't banned.", ephemeral=True)
            return
        except discord.Forbidden:
            await interaction.response.send_message("I do not have permission to unban this user.", ephemeral=True)
            return

        embed = discord.Embed(
            title="User Unbanned",
            color=discord.Color.green(),
            timestamp=interaction.created_at
        )
        embed=discord.Embed(title="User Unbanned", color=discord.Color.green(),timestamp=interaction.created_at)
        embed.add_field(name="User", value=f"{user} (ID: {user.id})", inline=False)
        embed.add_field(name="Unbanned by", value=f"{interaction.user} (ID: {interaction.user.id})", inline=False)
        embed.add_field(name="Reason", value=reason, inline=False)
        embed.set_footer(text=f"User ID: {user.id}")
        
        dm_embed = discord.Embed(
            title="User Unbanned",
            color=discord.Color.green(),
            timestamp=interaction.created_at
        )
        dm_embed=discord.Embed(title="You've been Unbanned", color=discord.Color.green(),timestamp=interaction.created_at)
        dm_embed.add_field(name="User", value=f"{user} (ID: {user.id})", inline=False)
        dm_embed.add_field(name="Unbanned by", value=f"{interaction.user} (ID: {interaction.user.id})", inline=False)
        dm_embed.add_field(name="Reason", value=reason, inline=False)
        dm_embed.set_footer(text=f"User ID: {user.id}")


        await interaction.response.send_message(embed=embed)
        await user.send_message(embed=dm_embed)
        await user.send_message("https://discord.gg/ks4ss3ZeGd")

#-------------------------------------------------END OF UNBAN COMMAND-------------------------------------------------

    
async def setup(bot: FSBot) -> None:
    await bot.add_cog(moderation_ban_cog(bot))
    await bot.add_cog(moderation_unban_cog(bot))
