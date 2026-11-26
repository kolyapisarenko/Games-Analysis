import time
import requests
import pandas as pd
from tqdm import tqdm
from pathlib import Path
from datetime import datetime, timezone

DATA_PATH = Path("./data/raw")
DATA_PATH.mkdir(parents=True, exist_ok=True)

def fetch_steamspy_page(page=0):
    url = f"https://steamspy.com/api.php?request=all&page={page}"
    resp = requests.get(url)
    return resp.json() if resp.status_code == 200 else {}

def fetch_app_tags(appid):
    url = f"https://steamspy.com/api.php?request=appdetails&appid={appid}"
    try:
        resp = requests.get(url, timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            tags = data.get("tags")
            if isinstance(tags, dict):
                return [{"appid": appid, "tag": tag, "votes": votes} for tag, votes in tags.items()]
    except requests.RequestException:
        pass
    return []

game_list = []
metric_list = []
tags_list = []

now = datetime.now(timezone.utc)

page_to_parse = 10

for page in tqdm(range(page_to_parse), desc="Games catalog", unit="pages"):
    data = fetch_steamspy_page(page=page)
    if not data:
        time.sleep(1)
        continue

    for appid_str, info in data.items():
        appid = int(appid_str)

        game_list.append({
            "appid": appid,
            "name": info.get("name"),
            "initial_price" : float(info.get("initialprice", 0) or 0) / 100.0 ,
            "price" : float(info.get("price", 0) or 0) / 100.0,
            "developer" : info.get("developer"),
            "publisher" : info.get("publisher")
        })

        owners_raw = info.get("owners", "0 .. 0").replace(",", "").split(" .. ")
        owners_min = int(owners_raw[0]) if len(owners_raw) == 2 else 0
        owners_max = int(owners_raw[1]) if len(owners_raw) == 2 else 0

        metric_list.append({
            "appid" : appid,
            "recorded_at" : now,
            "current_ccu" : info.get("ccu", 0),
            "positive" : info.get("positive", 0),
            "negative" : info.get("negative", 0),
            "owners_min" : owners_min,
            "owners_max" : owners_max
        })
    time.sleep(1.2)

df_games = pd.DataFrame(game_list)
df_metric = pd.DataFrame(metric_list)

for appid in tqdm(df_games["appid"], desc="Tegs download", unit="game"):
    tags_list.extend(fetch_app_tags(appid))
    time.sleep(1.1)

df_tags = pd.DataFrame(tags_list)

df_games.to_csv(DATA_PATH / "games.csv", index=False)
df_metric.to_csv(DATA_PATH / "metrics.csv", index=False)
df_tags.to_csv(DATA_PATH / "tags.csv", index=False)