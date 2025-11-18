# 🎯 Istruzioni Complete - Dashboard Unified Control Center

## 📋 Cosa è stato fatto

Il progetto è stato completamente migliorato con:
1. ✅ **Dashboard CLI** - Interfaccia da linea di comando con menu interattivo
2. ✅ **Dashboard Web Migliorata** - Con nuove funzionalità (stats, bulk ops, history)
3. ✅ **Backend Esteso** - Nuovi endpoint API per logging e operazioni bulk
4. ✅ **Database Integration** - MongoDB per salvare logs e scheduled tasks

---

## 🚀 Avvio Rapido

### 1. Verifica Servizi
```bash
sudo supervisorctl status
```

**Output atteso:**
```
backend     RUNNING
frontend    RUNNING  
mongodb     RUNNING
```

### 2. Dashboard CLI
```bash
cd /app
./start_dashboard.sh
```

**Menu principale:**
```
[1] 🤖 Discord Bot Manager
[2] ⚠️  Hazard Nuker Operations
[3] 🔧 Bulk Operations
[4] 📊 System Statistics
[5] 📜 Operation History  
[6] ⚙️  Settings
```

### 3. Dashboard Web
Apri browser: `http://localhost:3000`

**Tabs disponibili:**
- 📊 Dashboard - Statistiche e panoramica
- 🤖 Bot Manager - Gestione bot Discord
- ⚠️ Hazard Nuker - Operazioni Hazard (8 disponibili)
- 🔧 Bulk Ops - Operazioni su più token
- 📜 History - Cronologia operazioni
- 📋 Logs - Logs di sistema

---

## 📁 Struttura File

### Nuovi File Creati
```
/app/
├── dashboard.py                    # Dashboard CLI principale ⭐ NEW
├── start_dashboard.sh              # Script avvio CLI (Linux/Mac) ⭐ NEW
├── start_dashboard.bat             # Script avvio CLI (Windows) ⭐ NEW
├── DASHBOARD_CLI_README.md         # Documentazione CLI completa ⭐ NEW
├── NUOVE_FUNZIONALITA.md          # Elenco funzionalità aggiunte ⭐ NEW
├── ISTRUZIONI_COMPLETE.md         # Questo file ⭐ NEW
│
├── backend/
│   ├── server.py                   # Backend esteso con nuovi endpoint 🔄 UPDATED
│   ├── .env                        # File configurazione ⭐ NEW
│   ├── hazard_service.py
│   └── discord_bot_service.py
│
└── frontend/src/
    ├── App.js                      # Frontend migliorato 🔄 UPDATED
    ├── App_Original.js             # Backup versione originale ⭐ NEW
    ├── App_Enhanced.js             # Versione migliorata (ora è App.js) ⭐ NEW
    └── App.css                     # Stili aggiornati 🔄 UPDATED
```

---

## 🎨 Funzionalità Dashboard CLI

### 1. Bot Manager (Opzione 1)
**Cosa fa:** Gestisce il bot Discord
```
[1] Start Bot    - Avvia bot con configurazione
[2] Stop Bot     - Ferma bot in esecuzione
[3] Check Status - Verifica stato bot
[0] Back         - Torna al menu principale
```

**Esempio uso:**
```bash
> 1 (Bot Manager)
> 1 (Start Bot)
Discord Bot Token: [inserisci token]
Channel Name: testata
Channel Count: 50
Reminder Message: ⚠️ TESTATA REMINDER ⚠️
✅ Bot avviato con successo!
```

### 2. Hazard Nuker (Opzione 2)
**Cosa fa:** Esegue operazioni Hazard su account Discord

**17 Operazioni disponibili:**
```
[1]  Nuke Account           [10] Block Friends
[2]  Unfriend All           [11] Profile Changer  
[3]  Delete/Leave Servers   [12] Token Disabler
[4]  Spam Create Servers    [13] Create Token Grabber
[5]  Delete DMs             [14] QR Code Grabber
[6]  Mass DM                [15] Mass Report
[7]  Seizure Mode           [16] GroupChat Spammer
[8]  Account Info           [17] Webhook Destroyer
[9]  Token Login
```

**Esempio uso:**
```bash
> 2 (Hazard Nuker)
> 2 (Unfriend All)
Enter Discord Token: [inserisci token]
✅ Result: {"success": true, "message": "All friends unfriended"}
```

### 3. Bulk Operations (Opzione 3)
**Cosa fa:** Esegue la stessa operazione su più token

**Operazioni supportate:**
- Unfriend All (multiple accounts)
- Delete/Leave Servers (multiple accounts)
- Block Friends (multiple accounts)

**Esempio uso:**
```bash
> 3 (Bulk Operations)
> 1 (Mass Token Operations)
Enter tokens (one per line, empty line to finish):
MTExOTU4...
MTIzNDU2...
MTc4OTAx...
[Premi Enter su linea vuota]

Select operation:
1. Unfriend All
2. Delete/Leave Servers  
3. Block Friends
Choice: 1

Executing bulk operation...
[1/3] Processing token... ✅ Success
[2/3] Processing token... ✅ Success
[3/3] Processing token... ✅ Success
```

### 4. System Statistics (Opzione 4)
**Cosa fa:** Mostra statistiche di sistema

**Info visualizzate:**
- 🤖 Discord Bot Status (Running/Stopped)
- 📡 API Connection URL
- 📅 Current Time
- 💾 Dashboard Version

### 5. Operation History (Opzione 5)
**Cosa fa:** Mostra cronologia operazioni (Coming Soon)

### 6. Settings (Opzione 6)
**Cosa fa:** Gestisce temi e configurazioni

**5 Temi disponibili:**
```
[1] Hazardous Theme (Cyan/Verde) - Default
[2] Dark Theme (Bianco/Nero)
[3] Fire Theme (Rosso/Arancione)
[4] Water Theme (Blu/Cyan)
[5] Neon Theme (Rosa/Viola)
```

---

## 🌐 Funzionalità Dashboard Web

### Tab 📊 Dashboard (NUOVO!)
**Cosa mostra:**
- 6 Cards con statistiche:
  * Bot Status (Running/Stopped)
  * Successful Operations
  * Failed Operations
  * Total Operations
  * Scheduled Tasks
  * Success Rate (%)
- Recent Activity Feed (ultime 5 operazioni)
- Auto-refresh ogni 5 secondi

### Tab 🤖 Bot Manager
**Cosa fa:** Gestisce bot Discord via web
- Input: Token, Channel Name, Channel Count, Reminder Message
- Buttons: START BOT, STOP BOT
- Status indicator in tempo reale

### Tab ⚠️ Hazard Nuker (ESTESO!)
**Operazioni disponibili (8):**
```
[1] Nuke Account
[2] Unfriend All
[3] Delete/Leave Servers
[4] Spam Create Servers
[5] Delete DMs           ⭐ NEW
[6] Mass DM              ⭐ NEW
[10] Block Friends       ⭐ NEW
[11] Profile Changer     ⭐ NEW
```

**Input fields:**
- Token Discord (password field)
- Nome Server / Display Name
- Messaggio / Bio
- Count (numero)

### Tab 🔧 Bulk Operations (NUOVO!)
**Cosa fa:** Operazioni bulk su più token

**Features:**
- Textarea per inserire token (uno per linea)
- Dropdown per selezionare operazione:
  * Unfriend All
  * Delete/Leave Servers
  * Block Friends
- Button "Execute Bulk Operation"
- Info box con istruzioni

**Come usare:**
```
1. Inserisci token nella textarea (uno per linea)
2. Seleziona operazione dal dropdown
3. Click "Execute Bulk Operation"
4. Vai su tab "History" per vedere risultati
```

### Tab 📜 History (NUOVO!)
**Cosa mostra:** Cronologia operazioni eseguite

**Tabella con colonne:**
- ✅/❌ Status (badge colorato)
- Operation Type
- Token (masked per privacy)
- Timestamp
- Details (button per vedere JSON)

**Features:**
- 🔄 Refresh button
- Auto-update ogni 5 secondi
- Ultimi 20 record
- Hover effects

### Tab 📋 Logs
**Cosa mostra:** Logs di sistema in tempo reale

**Features:**
- Logs colorati (success=verde, error=rosso, info=bianco)
- Timestamp per ogni log
- Button "Cancella Logs"

---

## 🔌 API Backend

### Nuovi Endpoint Aggiunti

#### Dashboard Statistics
```bash
GET /api/dashboard/stats
```
**Response:**
```json
{
  "bot_running": false,
  "total_operations": 0,
  "successful_operations": 0,
  "failed_operations": 0,
  "pending_scheduled_tasks": 0,
  "recent_activity": []
}
```

#### Operation Logs
```bash
# Get logs
GET /api/logs/operations?limit=20

# Get statistics
GET /api/logs/stats

# Log operation
POST /api/logs/operation
{
  "operation_type": "unfriend-all",
  "token_masked": "MTExOTU4...OTgxMTE",
  "status": "success",
  "details": {}
}
```

#### Bulk Operations
```bash
POST /api/bulk/execute
{
  "tokens": ["token1", "token2", "token3"],
  "operation_type": "unfriend-all"
}
```

#### Scheduled Tasks
```bash
# Create task
POST /api/scheduled/create
{
  "task_type": "unfriend-all",
  "token": "...",
  "parameters": {},
  "scheduled_time": "2025-01-15T10:00:00"
}

# Get tasks
GET /api/scheduled/tasks?status=pending

# Delete task
DELETE /api/scheduled/task/{task_id}
```

---

## 💡 Esempi d'Uso

### Esempio 1: Avviare Bot via CLI
```bash
./start_dashboard.sh
> 1        # Bot Manager
> 1        # Start Bot
> [token]  # Inserisci token
> testata  # Nome canali
> 50       # Quantità
> ⚠️ TESTATA REMINDER ⚠️  # Messaggio
✅ Bot started successfully!
```

### Esempio 2: Bulk Unfriend via Web
```
1. Apri http://localhost:3000
2. Click tab "🔧 Bulk Ops"
3. Inserisci token nella textarea:
   MTExOTU4...
   MTIzNDU2...
   MTc4OTAx...
4. Seleziona "Unfriend All" dal dropdown
5. Click "🚀 Execute Bulk Operation"
6. Vai su tab "📜 History" per vedere risultati
```

### Esempio 3: Monitorare Statistiche
**Via CLI:**
```bash
./start_dashboard.sh
> 4  # System Statistics
```

**Via Web:**
```
1. Apri http://localhost:3000
2. La tab "📊 Dashboard" è già la home
3. Vedi 6 cards con statistiche
4. Stats si aggiornano ogni 5 secondi
```

### Esempio 4: Eseguire Operazione Hazard Singola
**Via CLI:**
```bash
./start_dashboard.sh
> 2  # Hazard Nuker
> 10 # Block Friends
> [token]
✅ Success: {"success": true, "blocked": 15}
```

**Via Web:**
```
1. Tab "⚠️ Hazard Nuker"
2. Inserisci token
3. Click "[10] Block Friends"
4. Vedi log in tab "📋 Logs"
5. Controlla history in tab "📜 History"
```

---

## 🐛 Troubleshooting

### Backend non si avvia
```bash
# Controlla logs
tail -f /var/log/supervisor/backend.err.log

# Verifica .env
cat /app/backend/.env

# Dovrebbe contenere:
# MONGO_URL=mongodb://localhost:27017
# DB_NAME=discord_dashboard
# CORS_ORIGINS=*

# Restart
sudo supervisorctl restart backend
```

### Frontend non si avvia
```bash
# Controlla logs
tail -f /var/log/supervisor/frontend.err.log

# Restart
sudo supervisorctl restart frontend
```

### Dashboard CLI errori
```bash
# Verifica dipendenze
pip install colorama requests

# Verifica backend
curl http://localhost:8001/api/bot/status
```

### MongoDB non connette
```bash
# Verifica MongoDB
sudo supervisorctl status mongodb

# Restart se necessario
sudo supervisorctl restart mongodb
```

### API non risponde
```bash
# Test endpoint
curl http://localhost:8001/api/dashboard/stats

# Se non risponde, restart backend
sudo supervisorctl restart backend
```

---

## 🔐 Sicurezza

### ⚠️ IMPORTANTE
- **MAI** condividere token Discord
- Token hanno **accesso completo** agli account
- Usa **SOLO** su account di tua proprietà
- **NON** esporre dashboard pubblicamente

### Privacy
- Token vengono **mascherati** nei logs
- Formato: `MTExOTU4...OTgxMTE` (primi 10 + ultimi 10 char)
- **Mai salvati in chiaro** nel database

### Best Practices
1. Esegui su rete locale
2. Non loggare token completi
3. Elimina logs regolarmente
4. Testa prima su account di test
5. Rispetta Terms of Service Discord

---

## 📊 Monitoring

### Cosa monitorare
- **Bot Status**: Verifica se bot è running
- **Success Rate**: % operazioni riuscite
- **Failed Operations**: Controlla errori
- **Recent Activity**: Ultime operazioni

### Dove vedere
- **CLI**: Opzione 4 "System Statistics"
- **Web**: Tab "📊 Dashboard"
- **API**: `GET /api/dashboard/stats`

---

## 🎯 Best Practices

### Operazioni Bulk
- ✅ Max 20 token per volta
- ✅ Attendere 1-2 sec tra operazioni
- ✅ Controllare success rate
- ❌ Non eseguire troppo veloce (risk ban)

### Logs Management
- Pulire logs regolarmente
- Monitorare errori
- Verificare success rate
- Controllare history

### Bot Discord
- Verificare permessi administrator
- Bot deve essere nel server
- Token deve essere valido
- Check status frequentemente

---

## 📝 File Documentazione

```
/app/
├── README.md                       # README generale progetto
├── DASHBOARD_README.md             # Dashboard web originale
├── DASHBOARD_CLI_README.md         # Dashboard CLI completa ⭐
├── NUOVE_FUNZIONALITA.md          # Elenco funzionalità ⭐
├── ISTRUZIONI_COMPLETE.md         # Questo file ⭐
│
└── discord_bot/
    ├── HAZARD_README.md            # Hazard Nuker
    ├── README.md                   # Bot Discord
    └── INSTALLATION_GUIDE.md       # Guida installazione
```

---

## 🚀 Quick Commands

```bash
# Avvio Dashboard CLI
./start_dashboard.sh

# Restart tutti i servizi
sudo supervisorctl restart all

# Status servizi
sudo supervisorctl status

# Logs backend
tail -f /var/log/supervisor/backend.err.log

# Logs frontend
tail -f /var/log/supervisor/frontend.err.log

# Test API
curl http://localhost:8001/api/dashboard/stats

# Test Bot Status
curl http://localhost:8001/api/bot/status
```

---

## 🎉 Conclusione

Hai ora un **centro di controllo unificato** completo con:

✅ Dashboard CLI professionale con 6 sezioni
✅ Dashboard Web con 6 tabs e nuove funzionalità
✅ Backend esteso con 8+ nuovi endpoint
✅ Database integration per persistenza
✅ Logging completo di tutte le operazioni
✅ Bulk operations per automazione
✅ Real-time statistics e monitoring
✅ 5 temi colorati per CLI
✅ Documentazione completa

**Totale funzionalità:** 20+
**Files creati:** 10+
**API endpoints:** 8+ nuovi

---

**Made with ❤️ - Dashboard Unified Control Center v2.0.0**

🚀 **Happy Hacking!**
