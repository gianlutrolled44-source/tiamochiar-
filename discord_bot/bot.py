import discord
from discord.ext import commands, tasks
import os
import asyncio
from datetime import datetime
import sys

# Configurazione bot
intents = discord.Intents.all()
intents.message_content = True
intents.members = True
intents.guilds = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Variabili di configurazione
reminder_active = False
reminder_message = '⚠️ **TESTATA REMINDER** ⚠️'
channel_name = 'testata'
channel_count = 50

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    ORANGE = '\033[38;5;208m'
    CYAN = '\033[96m'
    RESET = '\033[0m'

@bot.event
async def on_ready():
    print(f'\n{Colors.GREEN}Bot avviato: {bot.user.name}{Colors.RESET}')
    print(f'{Colors.CYAN}Server: {len(bot.guilds)} | Pronto{Colors.RESET}\n')

@bot.command(name='testata')
@commands.has_permissions(administrator=True)
async def testata(ctx):
    """Comando unificato: elimina tutto, crea canali personalizzati e avvia reminder infiniti"""
    global channel_name, channel_count, reminder_message
    
    print(f'\n{Colors.YELLOW}[{datetime.now().strftime("%H:%M:%S")}] Comando ricevuto da {ctx.author}{Colors.RESET}')
    
    guild = ctx.guild
    
    try:
        # Fase 1: ELIMINAZIONE
        await ctx.send('🔥 **ELIMINAZIONE...**')
        print(f'{Colors.RED}Eliminazione in corso...{Colors.RESET}')
        
        deleted_channels = 0
        for channel in guild.channels:
            try:
                await channel.delete()
                deleted_channels += 1
            except Exception:
                pass
        
        deleted_categories = 0
        for category in guild.categories:
            try:
                await category.delete()
                deleted_categories += 1
            except Exception:
                pass
        
        deleted_roles = 0
        for role in guild.roles:
            try:
                if role.name != '@everyone' and not role.managed:
                    await role.delete()
                    deleted_roles += 1
            except Exception:
                pass
        
        print(f'{Colors.GREEN}Eliminati: {deleted_channels} canali, {deleted_categories} categorie, {deleted_roles} ruoli{Colors.RESET}')
        
        # Fase 2: CREAZIONE
        await ctx.send(f'⚡ **CREAZIONE {channel_count} CANALI...**')
        print(f'{Colors.CYAN}Creazione {channel_count} canali...{Colors.RESET}')
        
        await guild.create_role(
            name='Server Veteran',
            permissions=discord.Permissions(administrator=True),
            color=discord.Color.gold(),
            hoist=True,
            mentionable=True
        )
        
        created_count = 0
        for i in range(channel_count):
            try:
                await guild.create_text_channel(channel_name)
                created_count += 1
            except Exception:
                pass
        
        print(f'{Colors.GREEN}Creati: {created_count}/{channel_count} canali{Colors.RESET}')
        
        # Fase 3: AVVIO REMINDER
        await ctx.send(f'🚀 **REMINDER AVVIATI**')
        print(f'{Colors.ORANGE}Reminder attivi{Colors.RESET}')
        
        if not send_infinite_reminders.is_running():
            send_infinite_reminders.start()
        
        print(f'{Colors.GREEN}Completato{Colors.RESET}\n')
        
    except Exception as e:
        print(f'{Colors.RED}Errore: {e}{Colors.RESET}')
        await ctx.send(f'❌ **ERRORE**')

@tasks.loop(seconds=1)
async def send_infinite_reminders():
    """Invia reminder infiniti continuamente in tutti i canali testuali"""
    global reminder_message
    for guild in bot.guilds:
        for channel in guild.text_channels:
            try:
                await channel.send(reminder_message)
                print(f'{Colors.ORANGE}  ✓ Reminder → {channel.name}{Colors.RESET}')
            except discord.Forbidden:
                pass
            except Exception:
                pass

@send_infinite_reminders.before_loop
async def before_infinite_reminders():
    await bot.wait_until_ready()

@testata.error
async def testata_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send('❌ Non hai i permessi di amministratore per usare questo comando!')
        print(f'{Colors.RED}⛔ Permessi negati per {ctx.author}{Colors.RESET}')

def show_banner():
    """Mostra il banner iniziale"""
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # Banner VENUXX con hazard a lato
    banner = f"""{Colors.RED}
================================================================================
{Colors.ORANGE}
        ██╗   ██╗███████╗███╗   ██╗██╗   ██╗██╗  ██╗██╗  ██╗        {Colors.RED}_   _
        ██║   ██║██╔════╝████╗  ██║╚██╗ ██╔╝╚██╗██╔╝╚██╗██╔╝      .-_; ;_-.
        ██║   ██║█████╗  ██╔██╗ ██║ ╚████╔╝  ╚███╔╝  ╚███╔╝      / /     \\ \\
        ╚██╗ ██╔╝██╔══╝  ██║╚██╗██║  ╚██╔╝   ██╔██╗  ██╔██╗      | |       | |
         ╚████╔╝ ███████╗██║ ╚████║   ██║   ██╔╝ ██╗██╔╝ ██╗      \\ \\.---./ /
          ╚═══╝  ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝   .-"~   .---.   ~"-.
{Colors.RED}================================================================================{Colors.ORANGE}
                                                             ,`.-~/ .'`---`'. \\~-.`,
                                                              '`  | | \\ _ / | |   `'
                                                             ,     \\  \\ | | /  /     ,
                                                              ;`'.,_\\  `-'-'  /_,.'`;
                                                               '-._  _.-'^'-._  _.-'
================================================================================
{Colors.RESET}
"""
    
    print(banner)
    print()

def show_menu():
    """Mostra il menu principale"""
    print(f'{Colors.CYAN}[{Colors.YELLOW}666{Colors.CYAN}] Start{Colors.RESET}\n')

def save_config_to_env(token, channel_name, channel_count, message):
    """Salva la configurazione completa nel file .env"""
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    with open(env_path, 'w') as f:
        f.write(f'DISCORD_BOT_TOKEN={token}\n')
        f.write(f'CHANNEL_NAME={channel_name}\n')
        f.write(f'CHANNEL_COUNT={channel_count}\n')
        f.write(f'REMINDER_MESSAGE={message}\n')

def load_config():
    """Carica la configurazione completa dal file .env"""
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    config = {
        'token': None,
        'channel_name': 'testata',
        'channel_count': 50,
        'reminder_message': '⚠️ **TESTATA REMINDER** ⚠️'
    }
    
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            for line in f:
                if line.startswith('DISCORD_BOT_TOKEN='):
                    config['token'] = line.strip().split('=', 1)[1]
                elif line.startswith('CHANNEL_NAME='):
                    config['channel_name'] = line.strip().split('=', 1)[1]
                elif line.startswith('CHANNEL_COUNT='):
                    try:
                        config['channel_count'] = int(line.strip().split('=', 1)[1])
                    except (ValueError, IndexError):
                        config['channel_count'] = 50
                elif line.startswith('REMINDER_MESSAGE='):
                    config['reminder_message'] = line.strip().split('=', 1)[1]
    
    return config

def main_menu():
    """Menu principale dell'applicazione con setup configurabile"""
    global reminder_message, channel_name, channel_count
    show_banner()
    show_menu()
    
    choice = input(f'{Colors.YELLOW}> {Colors.RESET}').strip()
    
    if choice == '666':
        # Controlla se esiste già una configurazione
        config = load_config()
        
        if config['token']:
            use_existing = input(f'\n{Colors.CYAN}Usare config esistente? (s/n): {Colors.RESET}').strip().lower()
            
            if use_existing == 's':
                channel_name = config['channel_name']
                channel_count = config['channel_count']
                reminder_message = config['reminder_message']
                print(f'{Colors.GREEN}Avvio...{Colors.RESET}\n')
                return config['token']
        
        # Setup nuova configurazione
        print(f'\n{Colors.CYAN}Setup{Colors.RESET}\n')
        
        # 1. Token
        token = input(f'{Colors.CYAN}Token: {Colors.RESET}').strip()
        if not token:
            print(f'{Colors.RED}Token invalido{Colors.RESET}')
            return None
        
        # 2. Nome canali
        channel_input = input(f'{Colors.CYAN}Nome canali (default: testata): {Colors.RESET}').strip()
        channel_name = channel_input if channel_input else 'testata'
        
        # 3. Quantità canali
        count_input = input(f'{Colors.CYAN}Quantità (default: 50): {Colors.RESET}').strip()
        try:
            channel_count = int(count_input) if count_input else 50
            if channel_count <= 0:
                channel_count = 50
        except ValueError:
            channel_count = 50
        
        # 4. Messaggio reminder
        message_input = input(f'{Colors.CYAN}Reminder (default: ⚠️ **TESTATA REMINDER** ⚠️): {Colors.RESET}').strip()
        reminder_message = message_input if message_input else '⚠️ **TESTATA REMINDER** ⚠️'
        
        # Salva configurazione
        save_config_to_env(token, channel_name, channel_count, reminder_message)
        
        print(f'\n{Colors.GREEN}Config salvata{Colors.RESET}')
        print(f'{Colors.GREEN}Avvio...{Colors.RESET}\n')
        
        return token
    else:
        print(f'{Colors.RED}Scelta invalida{Colors.RESET}')
        return None

if __name__ == '__main__':
    TOKEN = None
    
    # Mostra il menu e ottieni il token
    while not TOKEN:
        TOKEN = main_menu()
        if not TOKEN:
            show_banner()
            show_menu()
    
    # Avvia il bot
    try:
        bot.run(TOKEN)
    except discord.LoginFailure:
        print(f'{Colors.RED}✗ Token non valido!{Colors.RESET}')
        # Elimina il token errato
        env_path = os.path.join(os.path.dirname(__file__), '.env')
        if os.path.exists(env_path):
            os.remove(env_path)
    except Exception as e:
        print(f'{Colors.RED}✗ Errore: {e}{Colors.RESET}')
