import discord
from discord.ext import commands

TARGET_MESSAGE_ID = 1576638359890038795
ROLE_ID = 1576636453046321283
TARGET_EMOJI = "💥"


class ReactionRoleCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        

    # 新增貼圖，新增身分組
    @commands.Cog.listener()
    async def on_raw_reaction_add(self, payload):
        if payload.message_id != TARGET_MESSAGE_ID:
            return
        if str(payload.emoji) != TARGET_EMOJI:
            return

        guild = self.bot.get_guild(payload.guild_id)
        if guild is None:
            return
        
        member = guild.get_member(payload.user_id)
        role = guild.get_role(ROLE_ID)
        
        if member is None or role is None:
            return
        if member.bot:
            return

        await member.add_roles(role)

    # 取消貼圖，取消身分組
    @commands.Cog.listener()
    async def on_raw_reaction_remove(self, payload):
        if payload.message_id != TARGET_MESSAGE_ID:
            return
        if str(payload.emoji) != TARGET_EMOJI:
            return

        guild = self.bot.get_guild(payload.guild_id)
        if guild is None:
            return
        member = guild.get_member(payload.user_id)
        role = guild.get_role(ROLE_ID)
        if member is None or role is None:
            return
        if member.bot:
            return

        await member.remove_roles(role)

# 當主程式 bot.py 執行 bot.load_extension("cogs.reaction_role") 時
# py-cord 會自動來找這個 setup(bot) 函式。
def setup(bot):
    bot.add_cog(ReactionRoleCog(bot))