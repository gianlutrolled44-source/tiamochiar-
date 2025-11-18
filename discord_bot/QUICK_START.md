# 🚀 Quick Start - Bot Discord Testata v2.0

## ⚡ Avvio Rapido in 3 Passi

### 1️⃣ Installa Dipendenze
```bash
pip install -r requirements.txt
```

### 2️⃣ Avvia il Bot
```bash
python bot.py
```

### 3️⃣ Configura (solo primo avvio)
```
[>>>] Scelta: 666

🔑 Token Discord: [IL_TUO_TOKEN]
📢 Nome canali: raid-channel
🔢 Quantità: 100
💬 Messaggio reminder: 🔥 RAID IN CORSO 🔥
```

**✅ Fatto! Il bot è pronto!**

---

## 🎮 Uso nel Server Discord

### Comando Unico: `!testata`

Esegui nel tuo server Discord:
```
!testata
```

**Il bot farà automaticamente:**
1. 🔥 Elimina tutto (canali, categorie, ruoli)
2. ⚡ Crea N canali con nome personalizzato
3. 🚀 Avvia reminder infiniti

---

## 🔑 Dove Trovare il Token

1. Vai su: https://discord.com/developers/applications
2. Crea/Seleziona la tua applicazione
3. Vai in **"Bot"** → **"Reset Token"**
4. Copia il token e incollalo nel setup

---

## ⚙️ Permessi Richiesti

Nel Discord Developer Portal, abilita:

**Permessi Bot:**
- ✅ Administrator

**Intents (sezione Bot):**
- ✅ Presence Intent
- ✅ Server Members Intent
- ✅ Message Content Intent

---

## 📋 Configurazione

### Personalizzabile Durante il Setup:
- **Nome Canali** (es: "testata", "raid", "spam")
- **Quantità** (es: 50, 100, 200)
- **Messaggio Reminder** (es: "⚠️ TESTATA ⚠️")

### Salvato Automaticamente in `.env`:
```env
DISCORD_BOT_TOKEN=your_token_here
CHANNEL_NAME=testata
CHANNEL_COUNT=50
REMINDER_MESSAGE=⚠️ **TESTATA REMINDER** ⚠️
```

---

## 🔄 Riavvio Bot

**Avvii successivi:**
```bash
python bot.py
[>>>] Scelta: 666
Vuoi usare questa configurazione? (s/n): s
```

Risposta:
- **s** → Usa configurazione salvata
- **n** → Configura nuovamente

---

## ⚠️ Note Importanti

### 🔴 Comando DISTRUTTIVO
`!testata` elimina **TUTTO** dal server:
- Tutti i canali
- Tutte le categorie
- Tutti i ruoli (tranne @everyone e bot)

### 🔁 Reminder INFINITI
I reminder vengono inviati **continuamente** ogni secondo in tutti i canali.

### 🛑 Fermare i Reminder
Per fermare i reminder, devi:
1. Fermare il bot (CTRL+C nel terminale)
2. Oppure rimuovere i permessi bot dal server

---

## 🎯 Flusso Completo Comando !testata

```
!testata

↓

🔥 FASE 1: ELIMINAZIONE
├─ Elimina canali
├─ Elimina categorie
└─ Elimina ruoli
   ✅ Mostra contatori

↓

⚡ FASE 2: CREAZIONE
├─ Crea ruolo "Server Veteran" (admin)
└─ Crea N canali personalizzati
   ✅ Mostra progressi ogni 10 canali

↓

🚀 FASE 3: REMINDER INFINITI
└─ Invia messaggio personalizzato
   ✅ Ogni secondo in tutti i canali

↓

🎯 COMPLETATO!
```

---

## 💡 Suggerimenti

### Per Raid Server:
```
Nome: raid-channel
Quantità: 100-200
Messaggio: 🔥 RAID IN CORSO 🔥
```

### Per Spam:
```
Nome: spam
Quantità: 50-150
Messaggio: ⚠️ SPAM ALERT ⚠️
```

### Per Testata Classica:
```
Nome: testata
Quantità: 50
Messaggio: ⚠️ **TESTATA REMINDER** ⚠️
```

---

## 🐛 Problemi Comuni

### ❌ "Token non valido"
→ Verifica che il token sia corretto
→ Rigeneralo su Discord Developer Portal

### ❌ "Permessi negati"
→ Verifica di avere ruolo Administrator nel server
→ Verifica che il bot abbia permessi Administrator

### ❌ "Errore creando canali"
→ Potresti aver raggiunto il limite Discord
→ Riduci la quantità di canali

### ❌ Bot non risponde
→ Verifica che il bot sia online
→ Controlla il terminale per errori
→ Verifica gli Intents nel Developer Portal

---

## 📞 Supporto

**Created by:** NotVortex_ & Gianlu06  
**Version:** 2.0 - Advanced Edition  

Per problemi o domande, controlla:
1. `README.md` - Documentazione completa
2. `TEST_CHECKLIST.md` - Verifica configurazione
3. `ESEMPIO_SETUP.txt` - Esempi dettagliati

---

## 🎨 Interfaccia

```
          _   _
        .-_; ;_-.
       / /     \ \
      | |       | |
       \ \.---./ /
   .-"~   .---.   ~"-.

    ██╗   ██╗███████╗███╗   ██╗██╗   ██╗██╗  ██╗██╗  ██╗
    ██║   ██║██╔════╝████╗  ██║╚██╗ ██╔╝╚██╗██╔╝╚██╗██╔╝
    ██║   ██║█████╗  ██╔██╗ ██║ ╚████╔╝  ╚███╔╝  ╚███╔╝ 
    ╚██╗ ██╔╝██╔══╝  ██║╚██╗██║  ╚██╔╝   ██╔██╗  ██╔██╗ 
     ╚████╔╝ ███████╗██║ ╚████║   ██║   ██╔╝ ██╗██╔╝ ██╗
      ╚═══╝  ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝

══════════════════════════════════════════════════════════
   🎯 Discord Server Testata Bot - Advanced Edition 🎯
══════════════════════════════════════════════════════════
```

**⚡ Powered by VENUXX ⚡**
