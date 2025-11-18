# 🎯 Discord Bot Dashboard

Dashboard unificata per gestire **bot.py** (Discord Bot) e **Hazard.py** (Hazard Nuker) attraverso un'interfaccia web moderna.

## 🚀 Caratteristiche

### 🤖 Discord Bot (bot.py)
- Avvio/Stop del bot da interfaccia web
- Configurazione completa:
  - Token Discord
  - Nome canali personalizzato
  - Quantità canali da creare
  - Messaggio reminder personalizzato
- Comando `!testata`: Elimina tutto e ricrea con spam infinito

### ⚠️ Hazard Nuker (Hazard.py)
Tutte le 17 funzionalità complete e operative:

1. **Nuke Account** - Nuking completo dell'account
2. **Unfriend All** - Rimuovi tutti gli amici
3. **Delete/Leave Servers** - Elimina o abbandona tutti i server
4. **Spam Create Servers** - Crea server multipli
5. **DM Deleter** - Elimina cronologia DM
6. **Mass DM** - Messaggi di massa agli amici
7. **Seizure Mode** - Cambio rapido tema (effetto epilessia)
8. **Account Info** - Ottieni informazioni account
9. **Token Login** - Login tramite token
10. **Block Friends** - Blocca tutti gli amici
11. **Profile Changer** - Modifica profilo (bio, display name)
12. **Token Disabler** - Disabilita token Discord
13. **Create Token Grabber** - Crea token grabber
14. **QR Code Grabber** - Grabber QR code
15. **Mass Report** - Report di massa
16. **GroupChat Spammer** - Spam group chat
17. **Webhook Destroyer** - Spam webhook

### ⚙️ Settings
- **5 Temi disponibili**:
  - Hazardous (verde - default)
  - Dark (bianco/nero)
  - Fire (rosso/arancione)
  - Water (blu/cyan)
  - Neon (rosa/viola)

## 📁 Struttura del Progetto

```
/app/
├── backend/                    # FastAPI Backend
│   ├── server.py              # API principale
│   ├── discord_bot_service.py # Servizio bot Discord
│   ├── hazard_service.py      # Servizio Hazard
│   ├── requirements.txt       # Dipendenze Python
│   └── .env                   # Configurazione backend
│
├── frontend/                  # React Frontend
│   ├── src/
│   │   ├── App.js            # Componente principale
│   │   ├── App.css           # Stili con temi
│   │   ├── index.js          # Entry point
│   │   └── index.css         # Stili globali
│   ├── public/
│   │   └── index.html        # HTML template
│   ├── package.json          # Dipendenze Node
│   └── .env                  # Configurazione frontend
│
└── discord_bot/              # Bot originali
    ├── bot.py               # Bot Discord
    ├── Hazard.py            # Hazard Nuker
    └── util/                # Utility Hazard

```

## 🔧 API Endpoints

### Bot Discord
- `POST /api/bot/start` - Avvia il bot
- `POST /api/bot/stop` - Ferma il bot
- `GET /api/bot/status` - Stato del bot

### Hazard Nuker
- `POST /api/hazard/nuke-account`
- `POST /api/hazard/unfriend-all`
- `POST /api/hazard/delete-leave-servers`
- `POST /api/hazard/spam-create-servers`
- `POST /api/hazard/delete-dms`
- `POST /api/hazard/mass-dm`
- `POST /api/hazard/seizure-mode`
- `POST /api/hazard/account-info`
- `POST /api/hazard/token-login`
- `POST /api/hazard/block-friends`
- `POST /api/hazard/profile-changer`
- `POST /api/hazard/token-disable`
- `POST /api/hazard/create-token-grabber`
- `POST /api/hazard/qr-grabber`
- `POST /api/hazard/mass-report`
- `POST /api/hazard/groupchat-spam`
- `POST /api/hazard/webhook-destroyer`

### Temi
- `POST /api/theme/set` - Imposta tema
- `GET /api/theme/get` - Ottieni tema corrente

## 🖥️ Come Usare

### 1. Avvio Servizi
I servizi sono già configurati con supervisor:

```bash
sudo supervisorctl status
sudo supervisorctl restart all
```

### 2. Accesso Dashboard
Apri il browser e vai a: `http://localhost:3000`

### 3. Tab Discord Bot
1. Inserisci il tuo Discord Bot Token
2. Configura nome canali, quantità e messaggio
3. Clicca "START BOT"
4. Il bot sarà attivo e risponderà al comando `!testata`

### 4. Tab Hazard Nuker
1. Inserisci il Discord Token dell'account target
2. Seleziona l'operazione desiderata (1-17)
3. Inserisci i parametri richiesti nei prompt
4. L'operazione viene eseguita immediatamente

### 5. Tab Settings
- Cambia il tema visivo della dashboard
- 5 temi disponibili con colori diversi

## ⚠️ AVVERTENZE IMPORTANTI

### 🔴 USO RESPONSABILE
- Queste operazioni sono **DEFINITIVE e IRREVERSIBILI**
- Usa **SOLO** su account di tua proprietà
- **NON** usare per molestare o danneggiare altri utenti
- L'uso improprio può portare a:
  - Ban permanente da Discord
  - Azioni legali
  - Perdita permanente di dati

### 🔒 Sicurezza
- **MAI** condividere i tuoi token Discord
- I token hanno accesso completo al tuo account
- Mantieni la dashboard su rete locale
- Non esporre pubblicamente il backend

### 📜 Legalità
- Solo per scopi educativi/dimostrativi
- Rispetta i Terms of Service di Discord
- Responsabilità dell'utente per l'uso

## 🛠️ Tecnologie Utilizzate

- **Backend**: FastAPI, Discord.py, aiohttp
- **Frontend**: React, Axios
- **Database**: MongoDB
- **Server**: Uvicorn, Supervisor
- **Styling**: CSS puro con temi dinamici

## 🎨 Personalizzazione Temi

I temi modificano i colori della dashboard:
- **Hazardous**: Verde hacker style (#00ff00)
- **Dark**: Bianco e nero minimal (#ffffff)
- **Fire**: Rosso/Arancione caldo (#ff6600)
- **Water**: Blu/Cyan fresco (#00ccff)
- **Neon**: Rosa/Viola electric (#ff00ff)

## 📝 Note Tecniche

- Il bot Discord gira in background come task asincrono
- Le operazioni Hazard sono eseguite tramite Discord API
- I temi sono salvati in file locale `.dashboard_theme`
- Rate limiting implementato per evitare ban
- Gestione errori completa con messaggi user-friendly

## 🔄 Gestione Servizi

```bash
# Restart tutto
sudo supervisorctl restart all

# Restart solo backend
sudo supervisorctl restart backend

# Restart solo frontend
sudo supervisorctl restart frontend

# Visualizza logs
tail -f /var/log/supervisor/backend.err.log
tail -f /var/log/supervisor/frontend.err.log
```

## 🐛 Troubleshooting

### Backend non si avvia
```bash
# Controlla logs
tail -50 /var/log/supervisor/backend.err.log

# Verifica dipendenze
cd /app/backend
pip install -r requirements.txt
```

### Frontend non carica
```bash
# Controlla logs
tail -50 /var/log/supervisor/frontend.err.log

# Reinstalla dipendenze
cd /app/frontend
yarn install
```

### Bot non risponde
- Verifica che il token sia valido
- Controlla che il bot abbia i permessi amministratore
- Verifica che il bot sia invitato nel server

---

## 📄 Licenza

Questo progetto combina:
- **bot.py**: Custom implementation
- **Hazard.py**: Created by Rdimo (https://github.com/Rdimo)

⚠️ **DISCLAIMER**: Questa è una dimostrazione educativa/estetica. L'autore non è responsabile per l'uso improprio di questo software.

---

**Made with ❤️ by combining VENUXX Bot and Hazard Nuker**
