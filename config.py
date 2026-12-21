# © By Shashank shukla (Github = itzshukla) You are motherfucker if you Don't gives credits.

from decouple import config

API_ID = config("API_ID", cast=int)
API_HASH = config("API_HASH")
OWNER_ID = config("OWNER_ID", cast=int, default=6919199044)

SHUKLA = set(
    int(x) for x in config("SHUKLA", default=str(OWNER_ID)).split() if x.strip()
)
SHUKLA.add(OWNER_ID)

VIONS = set(
    int(x) for x in config("VIONS", default="-1001766825642").split() if x.strip()
)

BOT_TOKENS = []
for i in range(1, 11):
    token = config(f"BOT_TOKEN{i}", default="").strip()
    if token:
        BOT_TOKENS.append((i, token))