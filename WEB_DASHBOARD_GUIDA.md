# 🌐 HAZARD WEB DASHBOARD - GUIDA COMPLETA

## ✅ STATO SISTEMA

**✓ Backend FastAPI** - ATTIVO su `http://localhost:8001`
**✓ Frontend React** - ATTIVO su `http://localhost:3000`  
**✓ MongoDB Database** - ATTIVO su `localhost:27017`
**✓ Tutte le API Hazard** - FUNZIONANTI

---

## 🚀 AVVIO RAPIDO

### Metodo 1: Avvio Automatico (Raccomandato)
```bash
# Tutto in un colpo
./start_all.sh

# Oppure su Windows
start_all.bat
```

### Metodo 2: Avvio Manuale
```bash
# Backend
cd /app/backend
python server.py

# Frontend (nuovo terminale)
cd /app/frontend
yarn start
```

### Metodo 3: Con Supervisor (Produzione)
```bash
# Avvia entrambi
sudo supervisorctl restart all

# Solo backend
sudo supervisorctl restart backend

# Solo frontend  
sudo supervisorctl restart frontend

# Verifica stato
sudo supervisorctl status
```

---

## 🌐 ACCESSO DASHBOARD WEB

Apri il browser su: **http://localhost:3000**

### 🎨 Interfaccia Terminale Retro-Hacker
- **Tema**: Nero con testo verde fosforescente
- **Stile**: ASCII art e effetti neon
- **Design**: Ispirato ai terminali retro

---

## 📋 FUNZIONALITÀ DASHBOARD WEB

### 1️⃣ **BOT MANAGER** 🤖
Gestione completa del bot Discord:

#### Configurazione Bot
- **Discord Bot Token**: Token del bot (crea su discord.com/developers)
- **Channel Name**: Nome canali da creare (default: "testata")
- **Channel Count**: Numero di canali (default: 50)
- **Reminder Message**: Messaggio per i reminder

#### Comandi
- **START BOT**: Avvia il bot Discord
- **STOP BOT**: Ferma il bot in esecuzione
- **Status Live**: Aggiornamento automatico ogni 5 secondi

#### Funzionalità Bot
Una volta avviato, nel server Discord usa:
```
!testata
```
Questo comando:
1. 🔥 Elimina tutti canali/categorie/ruoli esistenti
2. ⚡ Crea N nuovi canali personalizzati
3. 🚀 Avvia reminder infiniti su tutti i canali

---

### 2️⃣ **HAZARD NUKER** ⚠️
Operazioni avanzate su account Discord:

#### ⚠️ IMPORTANTE
- Usa **SOLO** su account di tua proprietà
- Operazioni **IRREVERSIBILI**
- Richiede **User Token** (non bot token)

#### Come Ottenere User Token
1. Apri Discord Web (discord.com)
2. Premi `F12` (Developer Tools)
3. Vai su "Console"
4. Esegui: `(webpackChunkdiscord_app.push([[''],{},e=>{m=[];for(let c in e.c)m.push(e.c[c])}]),m).find(m=>m?.exports?.default?.getToken!==void 0).exports.default.getToken()`
5. Copia il token visualizzato

#### 💥 Operazioni Distruttive
| Operazione | Descrizione |
|-----------|-------------|
| **Unfriend All** | Rimuove tutti gli amici |
| **Leave Servers** | Abbandona/elimina tutti i server |
| **Block Friends** | Blocca tutti gli amici |
| **Delete DMs** | Elimina cronologia messaggi privati |

#### 🛠️ Operazioni Account
| Operazione | Descrizione |
|-----------|-------------|
| **Account Info** | Mostra informazioni account |
| **Token Login** | Login automatico con token |
| **Seizure Mode** | Cambio rapido tema (60s default) |
| **Disable Token** | Disabilita il token |

#### 📤 Mass Actions
| Operazione | Descrizione | Input |
|-----------|-------------|-------|
| **Mass DM** | Invia DM a tutti gli amici | Messaggio |
| **Spam Servers** | Crea server multipli | Nome + Quantità |

#### 🔧 Tools
| Operazione | Descrizione | Input |
|-----------|-------------|-------|
| **Token Grabber** | Crea grabber personalizzato | Webhook + Filename |
| **Webhook Spam** | Spam su webhook | Webhook + Messaggio + Count |

---

### 3️⃣ **OPERATIONS** 🔄
Monitoraggio operazioni in tempo reale:

#### Visualizzazione
- **Lista operazioni attive**
- **Progress bar** per ogni operazione
- **Stato in tempo reale**: running/completed/failed
- **Messaggi di progresso**

#### Controlli
- **Stop Operation**: Ferma operazione in corso
- **Auto-refresh**: Aggiornamento ogni 5 secondi

---

### 4️⃣ **STATISTICS** 📈
Dashboard statistiche complete:

#### Metriche Principali
- **Total Operations**: Operazioni totali eseguite
- **Successful**: Operazioni completate con successo
- **Failed**: Operazioni fallite
- **Pending Tasks**: Task programmati in attesa

#### Bot Status
- **Live indicator**: 🟢 Running / 🔴 Stopped
- **Visual feedback** immediato

---

## 🔌 API BACKEND

### Endpoints Principali

#### Bot Management
```bash
# Get bot status
GET /api/bot/status

# Start bot
POST /api/bot/start
{
  "token": "BOT_TOKEN",
  "channel_name": "testata",
  "channel_count": 50,
  "reminder_message": "⚠️ TESTATA REMINDER ⚠️"
}

# Stop bot
POST /api/bot/stop
```

#### Hazard Operations
```bash
# Unfriend all
POST /api/hazard/unfriend-all
{"token": "USER_TOKEN"}

# Delete/Leave servers
POST /api/hazard/delete-leave-servers
{"token": "USER_TOKEN"}

# Mass DM
POST /api/hazard/mass-dm
{"token": "USER_TOKEN", "message": "Hello!"}

# Create servers
POST /api/hazard/spam-create-servers
{"token": "USER_TOKEN", "server_name": "Test", "count": 10}

# E molti altri...
```

#### Dashboard Stats
```bash
# Get statistics
GET /api/dashboard/stats

# Get operation logs
GET /api/logs/operations?limit=50

# Get active operations
GET /api/hazard/operations/active
```

---

## 💾 DATABASE (MongoDB)

### Collezioni Utilizzate

#### `operation_logs`
Storico di tutte le operazioni:
```json
{
  "id": "uuid",
  "operation_type": "unfriend_all",
  "token_masked": "abc...xyz",
  "status": "success",
  "details": {},
  "timestamp": "2024-01-01T12:00:00Z"
}
```

#### `scheduled_tasks`
Task programmati:
```json
{
  "id": "uuid",
  "task_type": "unfriend-all",
  "token": "encrypted",
  "parameters": {},
  "scheduled_time": "2024-01-01T14:00:00Z",
  "status": "pending"
}
```

#### `status_checks`
Status checks del sistema:
```json
{
  "id": "uuid",
  "client_name": "web_dashboard",
  "timestamp": "2024-01-01T12:00:00Z"
}
```

---

## 🐛 TROUBLESHOOTING

### Backend non si avvia
```bash
# Controlla logs
tail -f /var/log/supervisor/backend.err.log

# Verifica MongoDB
sudo supervisorctl status mongodb

# Restart backend
sudo supervisorctl restart backend
```

### Frontend non si avvia
```bash
# Controlla logs
tail -f /var/log/supervisor/frontend.err.log

# Reinstalla dipendenze
cd /app/frontend
rm -rf node_modules yarn.lock
yarn install

# Restart frontend
sudo supervisorctl restart frontend
```

### Errore connessione API
```bash
# Verifica che backend sia attivo
curl http://localhost:8001/api/

# Controlla CORS
# Verifica che frontend sia su localhost:3000
```

### MongoDB connection error
```bash
# Verifica MongoDB
ps aux | grep mongo

# Restart MongoDB (se necessario)
sudo supervisorctl restart mongodb
```

### Operazioni Hazard non funzionano
1. **Verifica token**: Assicurati che il token sia valido
2. **Controlla rate limiting**: Discord ha limiti API
3. **Verifica permessi**: Il token deve avere i permessi necessari
4. **Check logs backend**: Potrebbero esserci errori API Discord

---

## 🔒 SICUREZZA

### ⚠️ AVVERTIMENTI IMPORTANTI

1. **NON condividere mai i token Discord**
   - Token bot hanno accesso completo al bot
   - User token hanno accesso completo all'account

2. **Usa solo su account di test**
   - Le operazioni Hazard sono IRREVERSIBILI
   - Account potrebbero essere bannati da Discord

3. **Rate Limiting**
   - Discord limita le richieste API
   - Operazioni massive potrebbero causare temporary ban

4. **Ambiente locale only**
   - Dashboard deve girare SOLO in rete locale
   - NON esporre pubblicamente su internet

5. **Backup prima di operazioni distruttive**
   - Esporta lista amici
   - Salva lista server
   - Backup messaggi importanti

---

## 📚 STRUTTURA PROGETTO

```
/app/
├── backend/                    # FastAPI Backend
│   ├── main.py                # App principale + routes
│   ├── server.py              # Entry point
│   ├── discord_bot_service.py # Service bot Discord
│   ├── hazard_service.py      # Service operazioni Hazard
│   ├── requirements.txt       # Dipendenze Python
│   └── .env                   # Configurazione ambiente
│
├── frontend/                  # React Frontend
│   ├── public/               # Static files
│   ├── src/
│   │   ├── App.js           # Componente principale
│   │   ├── App.css          # Stili dashboard
│   │   ├── index.js         # Entry point React
│   │   └── index.css        # Stili globali
│   ├── package.json         # Dipendenze Node.js
│   └── .env                 # Config React
│
├── discord_bot/              # Bot Discord standalone
│   ├── Hazard.py            # CLI Hazard originale
│   └── util/                # Utility functions
│
├── dashboard.py             # Dashboard CLI (terminale)
│
└── Scripts di avvio
    ├── start_all.sh         # Avvia tutto
    ├── start_backend.sh     # Solo backend
    └── start_frontend.sh    # Solo frontend
```

---

## 🎯 USE CASES

### Scenario 1: Test Bot Discord
```
1. Apri dashboard web → http://localhost:3000
2. Tab "Bot Manager"
3. Inserisci Bot Token
4. Configura parametri (nome canali, quantità, messaggio)
5. Click "Start Bot"
6. Nel server Discord: !testata
7. Bot esegue operazioni automaticamente
```

### Scenario 2: Cleanup Account Discord
```
1. Apri dashboard web
2. Tab "Hazard Nuker"  
3. Inserisci User Token
4. Seleziona operazioni (es: Unfriend All)
5. Operazione si avvia in background
6. Tab "Operations" per monitorare progresso
7. Stop manuale se necessario
```

### Scenario 3: Monitoring Operazioni
```
1. Tab "Operations"
2. Visualizza lista operazioni attive
3. Progress bar real-time
4. Stop operation se necessario
5. Check logs per dettagli
```

### Scenario 4: Statistiche Sistema
```
1. Tab "Statistics"
2. Visualizza metriche dashboard
3. Check bot status
4. Monitora successi/fallimenti
```

---

## 🔄 AGGIORNAMENTI E MANUTENZIONE

### Aggiornare Dipendenze
```bash
# Backend
cd /app/backend
pip install -r requirements.txt --upgrade

# Frontend
cd /app/frontend
yarn upgrade
```

### Clear Cache
```bash
# Backend cache
cd /app/backend
find . -type d -name __pycache__ -exec rm -rf {} +

# Frontend cache
cd /app/frontend
rm -rf node_modules/.cache
```

### Reset Database
```bash
# Accedi a MongoDB
mongo

# Seleziona database
use hazard_dashboard

# Elimina collezioni
db.operation_logs.drop()
db.scheduled_tasks.drop()
db.status_checks.drop()
```

---

## 📞 SUPPORTO

### Log Files
```bash
# Backend logs
tail -f /var/log/supervisor/backend.err.log
tail -f /var/log/supervisor/backend.out.log

# Frontend logs
tail -f /var/log/supervisor/frontend.err.log

# MongoDB logs
sudo journalctl -u mongodb -f
```

### Debug Mode
```bash
# Backend debug
cd /app/backend
uvicorn main:app --reload --log-level debug

# Frontend debug
cd /app/frontend
REACT_APP_DEBUG=true yarn start
```

---

## 📝 NOTE FINALI

### ✅ Cosa Funziona
- ✓ Dashboard web completa e responsive
- ✓ Bot Discord con comando !testata
- ✓ Tutte le 17 operazioni Hazard
- ✓ Monitoraggio real-time operazioni
- ✓ Statistiche e logs persistenti
- ✓ Auto-refresh status
- ✓ MongoDB integration completa
- ✓ Theme terminale retro-hacker

### 🎨 Design Features
- ✓ Tema nero/verde fosforescente
- ✓ ASCII art header
- ✓ Effetti neon e glow
- ✓ Animazioni smooth
- ✓ Progress bars animate
- ✓ Responsive design
- ✓ Alert system colorato

### 🚀 Performance
- ✓ React 18 ottimizzato
- ✓ FastAPI async operations
- ✓ MongoDB indexing
- ✓ Efficient state management
- ✓ Background tasks per operazioni lunghe

---

## ⚖️ DISCLAIMER

**⚠️ SOLO PER SCOPI EDUCATIVI/DIMOSTRATIVI**

Questo software è fornito "AS IS" senza garanzie. L'autore non è responsabile per:
- Violazioni Terms of Service Discord
- Ban o sospensioni account
- Perdita di dati
- Uso improprio del software
- Danni diretti o indiretti

Usa questo software **SOLO**:
- Su account di tua proprietà
- Per scopi educativi
- In ambienti di test controllati
- Rispettando le leggi locali

---

**Made with ❤️ by Rdimo | Enhanced Web Dashboard v2.0**

🎮 **READY TO HACK!** 🎮
