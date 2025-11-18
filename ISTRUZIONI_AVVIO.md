# 🚀 GUIDA AVVIO - Discord Bot Dashboard

## 📋 Prerequisiti

Prima di avviare l'applicazione, assicurati di avere installato:

1. **Python 3.8+** - [Download](https://www.python.org/downloads/)
2. **Node.js 16+** e **Yarn** - [Download Node.js](https://nodejs.org/)
3. **MongoDB** (opzionale, se vuoi database locale) - [Download](https://www.mongodb.com/try/download/community)

---

## 🎯 AVVIO RAPIDO

### Opzione 1: Avviare TUTTO (Consigliato)

Fai doppio click su:
```
start_all.bat
```

Questo avvierà automaticamente:
- ✅ Backend API (FastAPI) su http://localhost:8001
- ✅ Frontend Dashboard (React) su http://localhost:3000

Il browser si aprirà automaticamente dopo qualche secondo.

---

### Opzione 2: Avviare Singoli Componenti

#### Solo Backend API:
```
start_backend.bat
```
- API disponibile su: http://localhost:8001
- Documentazione API: http://localhost:8001/docs

#### Solo Frontend Dashboard:
```
start_frontend.bat
```
- Dashboard disponibile su: http://localhost:3000

#### Solo Discord Bot (Terminale):
```
start_discord_bot.bat
```
- Avvia il bot Discord in modalità terminale standalone

#### Solo Hazard Nuker (Terminale):
```
start_hazard.bat
```
- Avvia Hazard in modalità terminale standalone

---

## 🎮 Come Usare

### Dashboard Web (Frontend)

1. Apri http://localhost:3000 nel browser
2. Vedrai 3 tab:
   - **[1] Discord Bot**: Controlla il bot Discord
   - **[2] Hazard Nuker**: Operazioni avanzate
   - **[3] Logs**: Visualizza i log delle operazioni

### Discord Bot

1. Vai al tab "Discord Bot"
2. Inserisci:
   - **Token Discord**: Il tuo bot token da Discord Developer Portal
   - **Nome Canali**: Nome dei canali da creare (default: "testata")
   - **Quantità Canali**: Numero di canali da creare (default: 50)
   - **Messaggio Reminder**: Messaggio da inviare continuamente
3. Clicca "START BOT" per avviare
4. Nel server Discord usa il comando: `!testata`

### Hazard Nuker

⚠️ **ATTENZIONE**: Queste operazioni sono irreversibili!

1. Vai al tab "Hazard Nuker"
2. Inserisci il token Discord
3. Compila gli altri campi necessari
4. Scegli l'operazione:
   - **[1] Nuke Account**: Elimina tutto dall'account
   - **[2] Unfriend All**: Rimuovi tutti gli amici
   - **[3] Delete/Leave Servers**: Elimina/lascia tutti i server
   - **[4] Spam Create Servers**: Crea server in massa

---

## 🔧 Configurazione

### File .env

#### Backend (.env in `/backend/`)
```env
MONGO_URL=mongodb://localhost:27017/
DB_NAME=discord_bot_db
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

#### Frontend (.env in `/frontend/`)
```env
REACT_APP_BACKEND_URL=http://localhost:8001
PORT=3000
```

---

## 📝 Token Discord

Per ottenere un token Discord:

### Bot Token:
1. Vai su [Discord Developer Portal](https://discord.com/developers/applications)
2. Crea una "New Application"
3. Vai su "Bot" → "Add Bot"
4. Clicca "Reset Token" e copia il token
5. Abilita tutti gli "Privileged Gateway Intents"

### User Token (per Hazard):
⚠️ Usare user token viola i ToS di Discord - solo per scopi educativi!

---

## ❌ Risoluzione Problemi

### Errore "Porta già in uso"
- Backend usa porta 8001
- Frontend usa porta 3000
- Chiudi altri processi che usano queste porte

### Errore "pip non trovato"
- Assicurati che Python sia installato e nel PATH
- Reinstalla Python con l'opzione "Add to PATH"

### Errore "yarn non trovato"
- Installa Yarn: `npm install -g yarn`

### Backend non si connette
- Controlla che MongoDB sia avviato (se usi database locale)
- Oppure modifica MONGO_URL in `.env` per usare un database cloud

---

## 🛑 Arresto Servizi

Per fermare i servizi:
1. Chiudi le finestre del terminale
2. Oppure premi `CTRL+C` in ogni finestra

---

## 📁 Struttura Progetto

```
/app/
├── backend/              # FastAPI server
│   ├── server.py        # Main API
│   ├── discord_bot_service.py
│   ├── hazard_service.py
│   └── requirements.txt
│
├── frontend/            # React dashboard
│   ├── src/
│   │   ├── App.js      # Main component
│   │   ├── App.css     # Stili terminale
│   │   └── index.js
│   └── package.json
│
├── discord_bot/         # Bot Discord standalone
│   ├── bot.py          # Bot principale
│   ├── Hazard.py       # Hazard nuker
│   └── requirements.txt
│
└── *.bat               # File di avvio
```

---

## ⚠️ DISCLAIMER

Questo software è fornito solo per scopi educativi e dimostrativi.
L'uso di alcune funzionalità (specialmente Hazard Nuker) può violare i Termini di Servizio di Discord.
Gli sviluppatori non sono responsabili per un uso improprio del software.

---

## 🎨 Design

Il frontend usa un design ispirato ai terminali retro:
- ✅ Sfondo nero (#000000)
- ✅ Testo verde fosforescente (#00ff00)
- ✅ Font monospace (Courier New)
- ✅ Effetti neon e glow
- ✅ ASCII art header

---

## 📞 Supporto

Per problemi o domande, controlla i logs nel tab "Logs" della dashboard.

**Buon divertimento! 🎮**
