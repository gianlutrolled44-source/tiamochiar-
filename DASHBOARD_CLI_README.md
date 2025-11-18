# 🎯 Dashboard CLI - Unified Control Center

**Dashboard CLI v2.0.0** è un'interfaccia da linea di comando completa per gestire tutte le funzionalità del progetto.

## 🚀 Caratteristiche

### 📋 Menu Principale
La dashboard CLI offre 6 sezioni principali:

1. **🤖 Discord Bot Manager** - Gestione completa del bot Discord
2. **⚠️ Hazard Nuker Operations** - Tutte le 17 funzionalità Hazard
3. **🔧 Bulk Operations** - Operazioni multiple su più token
4. **📊 System Statistics** - Statistiche di sistema in tempo reale
5. **📜 Operation History** - Cronologia operazioni
6. **⚙️ Settings** - Gestione temi e configurazioni

## 🎨 Temi Disponibili

La dashboard supporta 5 temi colorati:
- **Hazardous** (Default) - Cyan/Verde stile hacker
- **Dark** - Bianco/Nero minimale
- **Fire** - Rosso/Arancione fuoco
- **Water** - Blu/Cyan acqua
- **Neon** - Rosa/Viola elettrico

## 📝 Come Usare

### Avvio Rapido

```bash
# Linux/Mac
./start_dashboard.sh

# Windows
start_dashboard.bat

# Oppure direttamente
python3 dashboard.py
```

### Prerequisiti
- Python 3.8+
- Backend FastAPI in esecuzione su `localhost:8001`
- Librerie: colorama, requests

### Installazione Dipendenze
```bash
pip install colorama requests
```

## 🤖 Bot Manager

### Funzionalità
1. **Start Bot** - Avvia il bot Discord
   - Richiede: Token, Nome canali, Quantità, Messaggio
2. **Stop Bot** - Ferma il bot in esecuzione
3. **Check Status** - Verifica stato del bot

### Esempio Uso
```
1. Seleziona opzione 1 (Bot Manager)
2. Seleziona opzione 1 (Start Bot)
3. Inserisci Discord Token
4. Configura parametri
5. Bot avviato!
```

## ⚠️ Hazard Nuker

### 17 Operazioni Disponibili

| # | Operazione | Descrizione |
|---|-----------|-------------|
| 1 | Nuke Account | Nuking completo account |
| 2 | Unfriend All | Rimuovi tutti gli amici |
| 3 | Delete/Leave Servers | Elimina/abbandona server |
| 4 | Spam Create Servers | Crea server multipli |
| 5 | Delete DMs | Elimina cronologia DM |
| 6 | Mass DM | Messaggi massa agli amici |
| 7 | Seizure Mode | Cambio rapido tema |
| 8 | Account Info | Info account Discord |
| 9 | Token Login | Login tramite token |
| 10 | Block Friends | Blocca tutti gli amici |
| 11 | Profile Changer | Modifica profilo |
| 12 | Token Disabler | Disabilita token |
| 13 | Create Token Grabber | Crea token grabber |
| 14 | QR Code Grabber | Grabber QR code |
| 15 | Mass Report | Report di massa |
| 16 | GroupChat Spammer | Spam group chat |
| 17 | Webhook Destroyer | Spam webhook |

### ⚠️ ATTENZIONE
- Operazioni **DEFINITIVE** e **IRREVERSIBILI**
- Usa **SOLO** su account di tua proprietà
- Rispetta i ToS di Discord
- Uso improprio può portare a ban permanente

## 🔧 Bulk Operations

### Operazioni Multiple
Esegui la stessa operazione su più token contemporaneamente.

**Operazioni Supportate:**
1. **Mass Token Operations**
   - Unfriend All (multiple accounts)
   - Delete/Leave Servers (multiple accounts)
   - Block Friends (multiple accounts)

2. **Scheduled Operations** (Coming Soon)
   - Programma operazioni per un orario specifico

3. **Batch Webhook Operations** (Coming Soon)
   - Operazioni massive su webhook

### Esempio Bulk Operation
```
1. Seleziona Bulk Operations
2. Seleziona Mass Token Operations
3. Inserisci tokens (uno per linea)
4. Premi Enter su linea vuota
5. Seleziona operazione
6. Esecuzione automatica su tutti i token
```

## 📊 System Statistics

Visualizza statistiche in tempo reale:
- 🤖 Stato Bot Discord
- 📡 Connessione API
- 📅 Data/Ora corrente
- 💾 Versione Dashboard

## 📜 Operation History

**Feature Coming Soon**

Mostrerà:
- Operazioni recenti eseguite
- Status (Success/Failed)
- Timestamp
- Token utilizzati (mascherati)
- Dettagli operazione

## ⚙️ Settings

### Cambio Tema
1. Seleziona Settings (opzione 6)
2. Scegli tema desiderato (1-5)
3. Tema applicato immediatamente

**Temi:**
- 1: Hazardous (Cyan/Verde) - Default
- 2: Dark (Bianco/Nero)
- 3: Fire (Rosso/Arancione)
- 4: Water (Blu/Cyan)
- 5: Neon (Rosa/Viola)

Il tema viene salvato e applicato automaticamente ad ogni avvio.

## 🔌 Integrazione con Backend

La dashboard CLI comunica con il backend FastAPI tramite API REST:

**URL API:** `http://localhost:8001/api`

### Endpoint Utilizzati
- `GET /api/bot/status` - Stato bot
- `POST /api/bot/start` - Avvia bot
- `POST /api/bot/stop` - Ferma bot
- `POST /api/hazard/*` - Operazioni Hazard (17 endpoint)
- `GET /api/logs/operations` - Logs operazioni
- `POST /api/bulk/execute` - Operazioni bulk

## 🛠️ Configurazione

### Variabili Ambiente
```bash
export BACKEND_URL="http://localhost:8001/api"
```

### File di Configurazione
- `.dashboard_theme` - Salva tema corrente

## 📱 Shortcut e Tips

### Scorciatoie Tastiera
- `Ctrl+C` - Esci dalla dashboard
- `0` - Torna al menu precedente (in sottomenu)

### Best Practices
1. Verifica che il backend sia attivo prima di avviare
2. Testa prima su account di test
3. Usa bulk operations per risparmiare tempo
4. Controlla i logs per debugging

## 🐛 Troubleshooting

### Dashboard non si avvia
```bash
# Verifica dipendenze
pip install colorama requests

# Verifica Python version
python3 --version  # Deve essere >= 3.8
```

### Errore connessione API
```bash
# Verifica backend
sudo supervisorctl status backend

# Restart backend
sudo supervisorctl restart backend

# Check logs
tail -f /var/log/supervisor/backend.err.log
```

### Temi non funzionano
```bash
# Resetta tema
rm .dashboard_theme
python3 dashboard.py
```

## 🔄 Aggiornamenti

### v2.0.0 (Current)
- ✅ Menu principale con 6 sezioni
- ✅ Bot Manager completo
- ✅ Hazard Nuker 17 operazioni
- ✅ Bulk operations base
- ✅ System stats
- ✅ 5 temi colorati
- ⏳ Operation history (coming)
- ⏳ Scheduled tasks (coming)

## 📄 Confronto CLI vs Web Dashboard

| Feature | CLI Dashboard | Web Dashboard |
|---------|--------------|---------------|
| Bot Manager | ✅ | ✅ |
| Hazard Operations | ✅ | ✅ |
| Bulk Operations | ✅ | ⏳ |
| System Stats | ✅ | ⏳ |
| Operation History | ⏳ | ⏳ |
| Temi | ✅ (5) | ✅ (5) |
| Accessibilità | Terminal | Browser |
| Automazione | ✅ | ⏳ |

## 🎯 Use Cases

### Scenario 1: Gestione Bot Rapida
```bash
./start_dashboard.sh
> 1 (Bot Manager)
> 1 (Start Bot)
> [Inserisci token]
> Bot attivo!
```

### Scenario 2: Operazione Bulk
```bash
./start_dashboard.sh
> 3 (Bulk Operations)
> 1 (Mass Token Operations)
> [Inserisci 10 token]
> 1 (Unfriend All)
> Operazioni eseguite su tutti i token
```

### Scenario 3: Check Status
```bash
./start_dashboard.sh
> 4 (System Statistics)
> [Visualizza tutte le statistiche]
```

## 🔐 Sicurezza

### ⚠️ IMPORTANTE
- **NON** condividere token Discord
- **NON** esporre la dashboard pubblicamente
- Usa **SOLO** in ambiente controllato
- I token hanno **accesso completo** agli account

### Best Security Practices
1. Esegui solo su rete locale
2. Non loggare token in chiaro
3. Elimina logs sensibili regolarmente
4. Usa account di test per sperimentare

## 📚 Documentazione Aggiuntiva

- **Backend API**: `/app/DASHBOARD_README.md`
- **Hazard Originale**: `/app/discord_bot/HAZARD_README.md`
- **Bot Discord**: `/app/discord_bot/README.md`

## 🤝 Supporto

Per problemi o domande:
1. Controlla logs backend: `tail -f /var/log/supervisor/backend.err.log`
2. Verifica connessione API
3. Testa con account di test

## 📝 License & Credits

- **Dashboard CLI**: Custom implementation
- **Hazard Nuker**: Created by Rdimo (https://github.com/Rdimo)
- **Bot Discord**: VENUXX Bot custom

⚠️ **DISCLAIMER**: Solo per scopi educativi/dimostrativi. L'autore non è responsabile per l'uso improprio.

---

**Made with ❤️ - Dashboard CLI v2.0.0**
