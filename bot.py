import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TOKEN")

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

class PseudoModal(discord.ui.Modal, title="Rejoindre le serveur"):
    pseudo = discord.ui.TextInput(
        label="Ton pseudo Minecraft (sans fautes !) :",
        placeholder="Ex: alayex_",
        required=True
    )
    
    async def on_submit(self, interaction: discord.Interaction):
        pseudo = self.pseudo.value.strip()

        channel = interaction.guild.get_channel(1476560560777859314)
        await channel.send(f"{interaction.user} a rejoint le serveur avec le pseudo : {pseudo}, /whitelist add {pseudo}")
        await interaction.response.send_message(f"Pseudo reçu : {self.pseudo.value} !", ephemeral=True) 
        role = interaction.guild.get_role(1442936095531597905)
        await interaction.user.add_roles(role)


class JoinView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    
    @discord.ui.button(label="Rejoindre le serveur ⚔️", style=discord.ButtonStyle.green, custom_id="rejoindre_btn")
    async def rejoindre(self, interaction: discord.Interaction, button: discord.ui.Button):
        role = interaction.guild.get_role(1442936095531597905)
        if role in interaction.user.roles:
            await interaction.response.send_message("T'as déjà le rôle !", ephemeral=True)
            return
        await interaction.response.send_modal(PseudoModal())

#@bot.tree.command(name="setup", description="place l'embed de bienvenue avec le bouton pour rejoindre le serveur")
#async def rejoindre(interaction: discord.Interaction):
 #   if not interaction.user.guild_permissions.administrator:
 #       await interaction.response.send_message("T'as pas la permission !", ephemeral=True)
  #      return
   # embed = discord.Embed(
    #    title="Rejoindre le serveur Minecraft",
     #   description="Clique sur le bouton ci-dessous pour rejoindre !",
      #  color=discord.Color.green()
    #)
    #view = JoinView()
    #channel = interaction.guild.get_channel(1442541231702937894)
    #await channel.send(embed=embed, view=view)

@bot.event
async def on_ready():
    bot.add_view(JoinView())
    await bot.tree.sync()
    print(f"Bot connecté en tant que {bot.user}")

bot.run(TOKEN)