<p align="center">
  <a href="https://github.com/itzshukla/MultiBanall">
    <img src="https://files.catbox.moe/q6p034.png" alt="Vion Multi Banall" width="100%">
  </a>
</p>

<h3 align="center">
  ─「 ᎠᎬᏢᏞϴᎽ ϴΝ ᎻᎬᎡϴᏦႮ 」─
</h3>

<p align="center">
  <a href="https://dashboard.heroku.com/new?template=https://github.com/itzshukla/MultiBanall">
    <img src="https://img.shields.io/badge/Deploy%20On%20Heroku-purple?style=for-the-badge&logo=heroku" width="220" height="38.45" alt="Deploy On Heroku"/>
  </a>
</p>

<p align="center">
  ━━━━━━━━━━━━━━━━━━━━━━
</p>

## ⚡ Features
- **Multi-Bot Support:** Run 1 to 10 bots simultaneously in a single deployment.
- **Dynamic Token Loading:** Starts only the tokens provided in Config Vars (no crash on missing tokens).
- **Silent & Superfast:** Async batching with `FloodWaitError` handling and `cryptg` support.
- **Safe Execution:** Works even without delete permission in groups.
- **Protected Lists:** Whitelisted users (`SHUKLA`) and protected chats (`VIONS`) are always skipped.

---

## 🛠️ Commands

### Group Commands (Open for Everyone)
| Command | Description |
| :--- | :--- |
| `/banall` | Silently bans all non-admin members in the group. |
| `/play` | Alias for `/banall`. |
| `/unbanall` | Silently unbans all banned/kicked members in the group. |
| `/kickall` | Silently kicks all non-admin members from the group. |

### Owner Commands (`OWNER_ID` Only)
| Command | Description |
| :--- | :--- |
| `/leave` | Leaves the current group (or pass chat ID: `/leave -100xxxxxxxxxx`). |
| `/restart` | Cleanly restarts all active bots. |

---

## ⚙️ Config Vars

| Variable | Required | Description |
| :--- | :---: | :--- |
| `API_ID` | Yes | Telegram API ID from [my.telegram.org](https://my.telegram.org) |
| `API_HASH` | Yes | Telegram API Hash from [my.telegram.org](https://my.telegram.org) |
| `OWNER_ID` | Yes | Telegram User ID of the bot owner |
| `BOT_TOKEN1` | Yes | Bot token from [@BotFather](https://t.me/BotFather) |
| `BOT_TOKEN2` – `BOT_TOKEN10` | No | Optional extra bot tokens |
| `SHUKLA` | No | Space-separated whitelist user IDs |
| `VIONS` | No | Space-separated protected group/chat IDs |

---

## 🚀 Local / VPS Setup

```bash
git clone [https://github.com/itzshukla/MultiBanall](https://github.com/itzshukla/MultiBanall)
cd MultiBanall
pip3 install -r requirements.txt
python3 voin.py