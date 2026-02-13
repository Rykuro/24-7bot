import discord
import asyncio
import os

VOICE_CHANNEL_ID = 1471914213172842526  # Your voice channel ID

TOKENS = [
    os.getenv("BOT_TOKEN_1"),
    os.getenv("BOT_TOKEN_2"),
    os.getenv("BOT_TOKEN_3"),
    os.getenv("BOT_TOKEN_4"),
    os.getenv("BOT_TOKEN_5"),
    os.getenv("BOT_TOKEN_6"),
    os.getenv("BOT_TOKEN_7"),
    os.getenv("BOT_TOKEN_8"),
    os.getenv("BOT_TOKEN_9"),
    os.getenv("BOT_TOKEN_10"),
]

intents = discord.Intents.default()
intents.guilds = True
intents.voice_states = True


class IdleVoiceBot(discord.Client):
    def __init__(self, token):
        super().__init__(intents=intents)
        self.token = token
        self.voice_client = None

    async def on_ready(self):
        print(f"{self.user} connected")
        await self.join_voice()

    async def join_voice(self):
        channel = self.get_channel(VOICE_CHANNEL_ID)

        if not isinstance(channel, discord.VoiceChannel):
            print("Invalid channel ID")
            return

        try:
            self.voice_client = await channel.connect(reconnect=True)

            # Server deafen to reduce bandwidth
            await self.voice_client.guild.me.edit(deafen=True)

            print(f"{self.user} joined voice (idle mode)")

        except Exception as e:
            print(f"{self.user} error: {e}")

    async def on_voice_state_update(self, member, before, after):
        # If bot gets disconnected → rejoin
        if member.id == self.user.id and after.channel is None:
            print(f"{self.user} disconnected. Rejoining...")
            await asyncio.sleep(5)
            await self.join_voice()


async def main():
    bots = []

    for token in TOKENS:
        bot = IdleVoiceBot(token)
        bots.append(bot)

    await asyncio.gather(*(bot.start(bot.token) for bot in bots))


asyncio.run(main())
