from discord.abc import Messageable
import emoji, discord
from discord import app_commands
from discord.ext import commands
from final_stand_bot import FSBot
import sqlite3
from sqlfunc import load_role_reacts 
import sqlfunc

def is_emojis(string):
    return string in emoji.EMOJI_DATA

#role react info
class react_role_cog(commands.Cog):
    def __init__(
        self, 
        bot:FSBot):
        self._bot = bot
        self.reaction_role_map={}

    @app_commands.command(
        name="role_react",
        description="Create a message that can be reacted to assign roles",
        )
    #what role react does
    @app_commands.describe(
        message="The message to react to",
        reaction1="The reaction to react with",
        role1=
        "The role to assign when reacted with the previously inputted reaction",
        reaction2="The reaction to react with",
        role2=
        "The role to assign when reacted with the previously inputted reaction",
        reaction3="The reaction to react with",
        role3=
        "The role to assign when reacted with the previously inputted reaction",
    )
    #create the message to start role react
    async def role_react(
        self,
        interaction: discord.Interaction,
        message: str,
        reaction1: str,
        role1: discord.Role,
        reaction2: str = None,
        role2: discord.Role = None,
        reaction3: str = None,
        role3: discord.Role = None,
    ):
        
        demojiR=emoji.demojize(reaction1)
        print("reaction:"+demojiR)
        print(type(demojiR))
        print("reaction:"+emoji.emojize(demojiR))
        valid_reactions = all(
            is_emojis(reaction) for reaction in [reaction1, reaction2, reaction3]
            if reaction)
        if valid_reactions:
            reactwrole = await interaction.channel.send(message)
            await reactwrole.add_reaction(reaction1)
            if reaction2:
                await reactwrole.add_reaction(reaction2)
            if reaction3:
                await reactwrole.add_reaction(reaction3)
    
            await interaction.response.send_message(
                "Role reaction message created successfully!", ephemeral=True)
            print("Message: ", message, "Reaction1: ", reaction1, "Role1: ", role1,
                  "Reaction2: ", reaction2, "Role2: ", role2, "Reaction3: ",
                  reaction3, "Role3: ", role3)
        else:
            await interaction.response.send_message(
                "One or more reactions are not valid emojis.", ephemeral=True)
        reaction1=emoji.demojize(reaction1)#[1:-1]
        if(reaction2!=None):
            reaction2=emoji.demojize(reaction2)
            role2id=role2.id
        else:
            role2id=None
        if(reaction3!=None):
            reaction3=emoji.demojize(reaction3)
            role3id=role3.id
        else:
            role3id=None
        print(reaction1)
        self.reaction_role_map[reactwrole.id] = {
            reaction1: role1,
            reaction2: role2,
            reaction3: role3
        }
        print(self.reaction_role_map)
        con=sqlite3.connect("database/role_react_database.db")
        cur=con.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS react_role (message TEXT, reaction1 TEXT, roleid1 TEXT, role1 TEXT, reaction2 TEXT, roleid2 TEXT, role2 TEXT,  roleid3 TEXT, reaction3 TEXT, role3 TEXT)")
        cur.execute(f"INSERT INTO react_role VALUES('{reactwrole.id}','{reaction1}','{role1.id}','{role1}','{reaction2}','{role2id}','{role2}','{reaction3}','{role3id}','{role3}')")
        
        
        con.commit()    
        con.close()
        load_role_reacts()
    #runs when a reaction is added
    
    @commands.Cog.listener()
    async def on_raw_reaction_add(self, payload: discord.RawReactionActionEvent):
        print("heard")
        role_changes = self._bot.get_channel(1249820364616241285)
    
        #check if the reactor was a bot (ignore)
        if payload.member.bot:
            return
        message_id = payload.message_id
        if message_id in self.reaction_role_map:
            role_map = self.reaction_role_map[message_id]
            
            #check if valid emoji
            print (emoji.demojize(payload.emoji.name))
            if emoji.demojize(payload.emoji.name) in role_map:
    
                role = role_map[emoji.demojize(payload.emoji.name)]
                if role:
    
                    guild = payload.guild_id
                    member = payload.member
    
                    if member is not None:
                        #assign role
                        await member.add_roles(role)
                        await role_changes.send(
                            f"{member.mention}, the {role.name} role has been assigned to you."
                        )
    
    
    #runs when a reaction is remove
    @commands.Cog.listener()
    async def on_raw_reaction_remove(self, payload: discord.RawReactionActionEvent):
    
        #finds the user that removed the reaction
        userObj = await self._bot.fetch_user(payload.user_id)
    
        #get the channel
        guildObj = self._bot.get_guild(payload.guild_id)
        meuser = await guildObj.fetch_member(userObj.id)
    
        memberObj = guildObj.get_member(payload.user_id)
        #type Member
        role_changes = self._bot.get_channel(1249820364616241285)
        if memberObj is not None:
    
            #check if bot
            if memberObj.bot:
                return
            message_id = payload.message_id
            print(sqlfunc.rolemsgBIG)
            if message_id in sqlfunc.rolemsgBIG[any,0]:
                print("found")
                role_map = self.reaction_role_map[message_id]
                if emoji.demojize(payload.emoji.name) in role_map:
                    role = role_map[emoji.demojize(payload.emoji.name)]
                    if role:
                        guildObj = payload.guild_id
    
                        if memberObj is not None:
                            #remove the role
                            await memberObj.remove_roles(role)
    
                            await role_changes.send(
                                f"{memberObj.mention}, the: {role.name} role has been removed from you."
                            )

async def setup(bot: FSBot) -> None:
    await bot.add_cog(react_role_cog(bot))

