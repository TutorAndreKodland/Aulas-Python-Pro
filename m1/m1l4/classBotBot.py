import discord
from discord.ext import commands

# A variável intents armazena as permissões do bot
intents = discord.Intents.default()
# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True

# Criar o bot passando o prefixo desejado e as permissões
# O prefixo define o que precisa ser digitado antes do comando (ex: $)
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Fizemos login como {bot.user}')

# Criando um comando dedicado para "hello"
@bot.command()
async def hello(ctx):
    await ctx.send("Hello!")

# Criando um comando dedicado para "bye"
@bot.command()
async def bye(ctx):
    await ctx.send("\U0001f642")

# Mantendo o comportamento de repetir (echo) as outras mensagens
@bot.event
async def on_message(message):
    # Evitar que o bot responda a si mesmo
    if message.author == bot.user:
        return

    # Pega o contexto da mensagem para saber se ela invocou um comando
    ctx = await bot.get_context(message)
    
    if ctx.valid:
        # Se for um comando válido ($hello ou $bye), processa o comando
        await bot.process_commands(message)
    else:
        # Se NÃO for um comando reconhecido, repete a mensagem (o seu "else" original)
        await message.channel.send(message.content)

# Insira o seu novo token aqui (de preferência, use variáveis de ambiente como .env)
bot.run("SEU_TOKEN_AQUI")