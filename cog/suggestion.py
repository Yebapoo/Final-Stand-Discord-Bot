from final_stand_bot import FSBot
from discord.ext import commands
from discord import app_commands


class suggestion_cog(commands.Cog):
    def __init__(self, bot: FSBot):
        self._bot = bot

    @app_commands.command(
      name="suggestion",
      description= "[command_description]",
    )
    
    @app_commands.describe(
        [inputs]="[inputs_description]",
    )
    
    async def suggestion(
        self,
        interaction:discord.Interaction,
        [inputs]: [inputs_rule],
    ):
        [function_script]
    
async def setup(bot: FSBot) -> None:
    await bot.add_cog(suggestion_cog(bot))
