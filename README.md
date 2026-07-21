# 📿 Azkar Telegram Bot — بوت الأذكار اليومية

Automatically sends **Azkar Sabah** and **Azkar Masa** images to your Telegram group every day at Algeria time.

| أذكار | Dhikr | Time (DZ) |
|-------|-------|-----------|
| 🌅 أذكار الصباح | Azkar Sabah | **05:00 AM** |
| 🌙 أذكار المساء | Azkar Masa  | **05:30 PM** |
| 😴 أذكار النوم | Azkar Sleep | **10:15 PM** |
| 📖 سورة الملك | Surat Al Mulk | **10:00 PM** |
| 📿 ورد القرآن | Quran Wird Reminder | **01:30 PM** |
| 🌸 سنن الجمعة | Sunan Al-Jumuaa (Thursdays) | **09:00 PM** |
| 🌟 سورة الكهف | Surat Al-Kahf (Fridays) | **09:00 AM** |

---

## 📁 Project Structure

```
azkar_bot/
├── bot.py               ← main bot script
├── azkar_sabah.jpg      ← morning azkar image
├── azkar_masa.jpg       ← evening azkar image
├── requirements.txt
├── .env.example
├── azkar_bot.service    ← Linux systemd service (optional)
└── README.md
```

---

## ⚙️ Setup Guide (Step by Step)

### Step 1 — Create a Telegram Bot

1. Open Telegram and search for **@BotFather**
2. Send `/newbot` and follow the instructions
3. Copy the **API Token** you receive (looks like `123456:ABC-DEF...`)

---

### Step 2 — Get your Group Chat ID

1. Add your new bot to the Telegram group
2. Also add **@userinfobot** to the group (temporarily)
3. Send any message in the group — @userinfobot will reply with the **Chat ID**
4. The group Chat ID starts with `-100...`  (example: `-1009876543210`)
5. Remove @userinfobot after you get the ID

**OR** use this URL in your browser (replace TOKEN):
```
https://api.telegram.org/botTOKEN/getUpdates
```
Look for `"chat":{"id":` in the response.

---

### Step 3 — Install Python dependencies

```bash
# Make sure Python 3.10+ is installed
python3 --version

# Install required packages
pip install -r requirements.txt
```

---

### Step 4 — Configure the Bot

**Option A — Edit bot.py directly:**
Open `bot.py` and change these two lines near the top:
```python
BOT_TOKEN = "123456:ABC-DEF..."        # ← paste your token
CHAT_ID   = "-1009876543210"           # ← paste your group ID
```

**Option B — Use environment variables (recommended for servers):**
```bash
cp .env.example .env
nano .env   # fill in BOT_TOKEN and CHAT_ID
export $(cat .env | xargs)
```

---

### Step 5 — Put the images in the bot folder

Make sure these two files are in the same folder as `bot.py`:
- `azkar_sabah.jpg`
- `azkar_masa.jpg`

---

### Step 6 — Run the Bot

```bash
python3 bot.py
```

You should see:
```
🤖 Azkar Bot is running …
   🌅 Azkar Sabah  → 05:00 AM Algeria Time
   🌙 Azkar Masa   → 05:30 PM Algeria Time
```

---

## 🖥️ Keep it running 24/7 (Linux VPS / Server)

### Option A — Keep running with `screen`

```bash
screen -S azkar_bot
python3 bot.py
# Press Ctrl+A then D to detach
```

To reattach: `screen -r azkar_bot`

### Option B — Run as a systemd service (recommended)

```bash
# 1. Edit the service file — replace YOUR_LINUX_USERNAME with your actual username
nano azkar_bot.service

# 2. Copy to systemd
sudo cp azkar_bot.service /etc/systemd/system/

# 3. Enable and start
sudo systemctl daemon-reload
sudo systemctl enable azkar_bot
sudo systemctl start azkar_bot

# 4. Check status
sudo systemctl status azkar_bot
```

---

## 💬 Manual Commands

Once the bot is running, you (as admin) can also trigger azkar manually:

| Command | Action |
|---------|--------|
| `/start` | Show bot info |
| `/sabah` | Send morning azkar now |
| `/masa`  | Send evening azkar now |

---

## 🐞 Troubleshooting

| Problem | Fix |
|---------|-----|
| `Bot token invalid` | Double-check BOT_TOKEN from BotFather |
| `Chat not found` | Make sure the bot is **admin** in the group |
| `No messages sent` | Bot must be added to the group before it can send |
| Images not found | Confirm `azkar_sabah.jpg` & `azkar_masa.jpg` are in the same folder |

---

## ✅ Free Hosting Options

If you don't have a server, you can run this bot for free on:
- **[Railway.app](https://railway.app)** — free tier available
- **[Render.com](https://render.com)** — free background workers
- **[PythonAnywhere.com](https://pythonanywhere.com)** — free Python hosting

---

بارك الله فيك وجعله في ميزان حسناتك 🤲
