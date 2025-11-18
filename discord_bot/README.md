# 🎯 Bot Discord Testata - Advanced Edition

## ✨ Funzionalità Principali

### Comando Unificato: **!testata**

Un singolo comando potente che esegue automaticamente 3 fasi:

**🔥 FASE 1: ELIMINAZIONE TOTALE**
   - Elimina tutti i canali testuali e vocali
   - Elimina tutte le categorie
   - Elimina tutti i ruoli (tranne @everyone e ruoli gestiti)

**⚡ FASE 2: CREAZIONE**
   - Crea automaticamente il ruolo "Server Veteran" con permessi amministratore
   - Crea N canali con nome personalizzato (configurabile durante il setup)

**🚀 FASE 3: REMINDER INFINITI**
   - Avvia reminder automatici infiniti in tutti i canali (ogni secondo)
   - Messaggio personalizzabile durante il setup
   - I reminder partono DOPO aver creato tutti i canali

## 🚀 Installazione & Avvio

1. **Installa le dipendenze:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Avvia il bot:**
   ```bash
   python bot.py
   ```

3. **Setup Configurazione:**
   - Il bot mostrerà un'interfaccia ASCII art migliorata con hazard icon e banner VENUXX
   - Digita `666` e premi INVIO
   - Inserisci il tuo **Token Discord**
   - Scegli il **Nome dei Canali** da creare (es: "testata", "raid", "spam")
   - Imposta la **Quantità di Canali** (es: 50, 100, 200)
   - Personalizza il **Messaggio Reminder** (es: "⚠️ TESTATA REMINDER ⚠️")
   - La configurazione verrà salvata automaticamente nel file `.env`
   - Il bot si avvierà automaticamente

## 🔑 Come Ottenere il Token Discord

1. Vai su [Discord Developer Portal](https://discord.com/developers/applications)
2. Crea una nuova applicazione o seleziona una esistente
3. Vai su "Bot" nel menu laterale
4. Clicca "Reset Token" per vedere il token
5. Copia il token nel file `.env`

## ⚙️ Permessi Bot Richiesti

Assicurati che il bot abbia questi permessi:
- Administrator (per eliminare canali e ruoli)
- Manage Channels
- Manage Roles
- Send Messages
- Read Message History

## 🎯 Intent Richiesti

Nel Discord Developer Portal, abilita:
- Presence Intent
- Server Members Intent
- Message Content Intent

## 💡 Note Importanti

- Il comando `!testata` è **DISTRUTTIVO** - elimina tutto dal server!
- I reminder sono **INFINITI** - vengono inviati ogni secondo continuamente
- I reminder partono **DOPO** aver completato eliminazione e creazione canali
- Il bot deve avere permessi amministratore per funzionare
- La configurazione è **personalizzabile** (nome canali, quantità, messaggio)

## 🎨 Interfaccia Migliorata

Il bot mostra un'interfaccia colorata elegante nel terminale con:
- ☠️ Emoji Hazard simbolo in rosso
- 🎯 Banner ASCII art VENUXX in arancione
- 🎮 Menu principale pulito e moderno
- ⚙️ Setup configurazione guidato interattivo
- 📋 Riepilogo dettagliato della configurazione
- ✅ Messaggi di successo in verde con emoji
- ❌ Errori in rosso con indicatori chiari
- ⚠️ Avvisi in giallo per operazioni importanti
- 💬 Info e progressi con colori distintivi
- ⏰ Timestamp per ogni azione importante
- 📊 Contatori per eliminazioni e creazioni

## 📝 Esempio Output

### Menu Iniziale:
```
              _   _
            .-_; ;_-.
           / /     \ \
          | |       | |
           \ \.---./ /
       .-"~   .---.   ~"-.
     ,`.-~/ .'`---`'. \~-.`,
      '`  | | \ _ / | |   `'
    ,     \  \ | | /  /     ,
     ;`'.,_\  `-'-'  /_,.'`;
      '-._  _.-'^'-._  _.-'

        ██╗   ██╗███████╗███╗   ██╗██╗   ██╗██╗  ██╗██╗  ██╗
        ██║   ██║██╔════╝████╗  ██║╚██╗ ██╔╝╚██╗██╔╝╚██╗██╔╝
        ██║   ██║█████╗  ██╔██╗ ██║ ╚████╔╝  ╚███╔╝  ╚███╔╝ 
        ╚██╗ ██╔╝██╔══╝  ██║╚██╗██║  ╚██╔╝   ██╔██╗  ██╔██╗ 
         ╚████╔╝ ███████╗██║ ╚████║   ██║   ██╔╝ ██╗██╔╝ ██╗
          ╚═══╝  ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝
══════════════════════════════════════════════════════════════════
       🎯 Discord Server Testata Bot - Advanced Edition 🎯
══════════════════════════════════════════════════════════════════

╔════════════════════════════════════════════════════════════════╗
║                    🎮 MENU PRINCIPALE 🎮                      ║
╚════════════════════════════════════════════════════════════════╝

  [666] → Avvia Bot Testata

[>>>] Scelta: _
```

### Bot Avviato:
```
╔══════════════════════════════════════════════════╗
║     🎯 Bot Discord Avviato con Successo! 🎯     ║
╚══════════════════════════════════════════════════╝

📱 Bot: TestataBot
🆔 ID: 1234567890123456789
🌐 Server connessi: 3

⚡ Configurazione Attiva:
  • Nome Canali: testata
  • Quantità: 50
  • Messaggio Reminder: ⚠️ **TESTATA REMINDER** ⚠️

✅ Bot pronto per il comando !testata
```
