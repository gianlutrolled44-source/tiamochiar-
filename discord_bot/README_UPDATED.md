# 🎯 Bot Discord Testata - Advanced Edition

## ✨ Caratteristiche Principali

### 🎮 Comando Unificato: `!testata`

Un singolo comando potente che esegue tutto:

**FASE 1: ELIMINAZIONE TOTALE** 🔥
- Elimina tutti i canali testuali e vocali
- Elimina tutte le categorie
- Elimina tutti i ruoli (tranne @everyone e ruoli gestiti dal sistema)

**FASE 2: CREAZIONE** ⚡
- Crea automaticamente il ruolo "Server Veteran" con permessi amministratore
- Crea N canali con nome personalizzato (configurabili durante il setup)

**FASE 3: REMINDER INFINITI** 🚀
- Avvia reminder automatici infiniti in tutti i canali
- Messaggio personalizzabile durante il setup
- I reminder vengono inviati continuamente ogni secondo

---

## 🚀 Installazione & Avvio

### 1️⃣ Installa le dipendenze
```bash
pip install -r requirements.txt
```

### 2️⃣ Avvia il bot
```bash
python bot.py
```

### 3️⃣ Setup Configurazione
Quando appare il menu:
1. Digita `666` e premi INVIO
2. Inserisci il **Token Discord** del tuo bot
3. Scegli il **Nome dei Canali** (es: "testata", "raid", "spam")
4. Imposta la **Quantità di Canali** da creare (es: 50, 100, 200)
5. Personalizza il **Messaggio Reminder** (es: "⚠️ TESTATA REMINDER ⚠️")

La configurazione verrà salvata automaticamente nel file `.env` e riutilizzata ai prossimi avvii!

---

## 🎨 Interfaccia Migliorata

### Menu Iniziale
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

### Output Bot Avviato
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

---

## 🔑 Come Ottenere il Token Discord

1. Vai su [Discord Developer Portal](https://discord.com/developers/applications)
2. Crea una nuova applicazione o seleziona una esistente
3. Vai su **"Bot"** nel menu laterale
4. Clicca **"Reset Token"** per vedere il token
5. Copia il token e incollalo durante il setup

---

## ⚙️ Permessi Bot Richiesti

Nel Discord Developer Portal, assicurati che il bot abbia:

### Permessi:
- ✅ **Administrator** (per eliminare canali e creare ruoli)
- ✅ Manage Channels
- ✅ Manage Roles
- ✅ Send Messages
- ✅ Read Message History

### Intents (nella sezione Bot):
- ✅ **Presence Intent**
- ✅ **Server Members Intent**
- ✅ **Message Content Intent**

---

## 📋 Esempio Utilizzo

### 1. Esegui il comando nel tuo server Discord:
```
!testata
```

### 2. Il bot eseguirà automaticamente:
```
🔥 FASE 1: ELIMINAZIONE TOTALE IN CORSO...
   ✓ Eliminati 45 canali
   ✓ Eliminate 5 categorie
   ✓ Eliminati 8 ruoli

⚡ FASE 2: CREAZIONE 50 CANALI "TESTATA"...
   ✓ Ruolo "Server Veteran" creato!
   ✓ Creati 50/50 canali

🚀 FASE 3: AVVIO REMINDER INFINITI...
   💬 Messaggio: ⚠️ **TESTATA REMINDER** ⚠️
   ✅ Reminder infiniti avviati!

🎯 COMANDO !testata COMPLETATO CON SUCCESSO! 🎯
```

---

## ⚠️ Avvertenze Importanti

🔴 **Il comando `!testata` è DISTRUTTIVO** - elimina TUTTO dal server!  
🔴 **I reminder sono INFINITI** - vengono inviati continuamente ogni secondo  
🔴 **Richiede permessi amministratore** per funzionare correttamente  
🔴 **Usa con cautela** - l'operazione è irreversibile  

---

## 📁 Struttura File

```
discord_bot/
├── bot.py              # Script principale del bot
├── requirements.txt    # Dipendenze Python
├── .env                # Configurazione (auto-generato)
├── README.md           # Documentazione
└── ISTRUZIONI.txt      # Istruzioni dettagliate
```

---

## 💡 Vantaggi della Versione Advanced

✨ **Setup Configurabile**
- Nome canali personalizzabile
- Quantità canali personalizzabile
- Messaggio reminder personalizzabile

🎯 **Comando Unificato**
- Tutto in un singolo comando `!testata`
- Flusso automatico: Elimina → Crea → Avvia Reminder

🎨 **Interfaccia Migliorata**
- Design più pulito e moderno
- Colori e simboli per facile lettura
- Log dettagliati di ogni operazione

💾 **Configurazione Persistente**
- Salvataggio automatico in `.env`
- Riutilizzo della configurazione ai prossimi avvii
- Possibilità di modificare la configurazione

---

## 🎮 Credits

**Created by:** NotVortex_ & Gianlu06  
**Version:** Advanced Edition  
**License:** MIT  

---

## 🆘 Supporto

Per problemi o domande:
1. Verifica di aver abilitato tutti gli Intent richiesti
2. Controlla che il bot abbia permessi amministratore nel server
3. Assicurati che il token sia valido e non scaduto

---

**⚡ Powered by VENUXX - Advanced Discord Bot Technology ⚡**
