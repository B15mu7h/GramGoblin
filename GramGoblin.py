#!/usr/bin/env python3
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

INPUT_FILE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("targets.txt")
OUT_FILE = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("tg_all_reports.json")

if not INPUT_FILE.exists():
    sys.exit(f"Input file not found: {INPUT_FILE}")

def call(token: str, method: str, params: dict | None = None) -> dict:
    url = f"https://api.telegram.org/bot{token}/{method}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(url, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        return {"ok": False, "http_status": e.code, "error": body}
    except Exception as e:
        return {"ok": False, "error": str(e)}

def collect_ids(obj, users: set, files: set):
    if isinstance(obj, dict):
        if "id" in obj and ("is_bot" in obj or "first_name" in obj):
            users.add(obj["id"])
        if "file_id" in obj:
            files.add(obj["file_id"])
        for v in obj.values():
            collect_ids(v, users, files)
    elif isinstance(obj, list):
        for item in obj:
            collect_ids(item, users, files)

def save_output(data: dict):
    OUT_FILE.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

master_report = {
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "source_file": str(INPUT_FILE),
    "total_pairs_processed": 0,
    "index": [],
    "bots": {},
}

lines = INPUT_FILE.read_text(encoding="utf-8").splitlines()
pair_count = 0

for line_num, raw_line in enumerate(lines, start=1):
    line = raw_line.strip()
    if not line or line.startswith("#"):
        continue

    parts = [p.strip() for p in line.replace("\t", ",").split(",") if p.strip()]
    if len(parts) < 2:
        print(f"[Line {line_num}] Skipping invalid line (expected TOKEN,CHAT_ID)")
        continue

    pair_count += 1
    token, chat_id = parts[0], parts[1]
    bot_id = token.split(":", 1)[0]
    bot_key = f"bot_{bot_id}"

    # Query bot-level metadata once per unique bot token
    if bot_key not in master_report["bots"]:
        me = call(token, "getMe")
        updates = call(token, "getUpdates", {"timeout": 0, "limit": 100})
        bot_username = (me.get("result") or {}).get("username") or "unknown"

        master_report["bots"][bot_key] = {
            "bot_id": bot_id,
            "bot_username": bot_username,
            "bot_info": {
                "me": me,
                "webhook": call(token, "getWebhookInfo"),
                "commands": call(token, "getMyCommands"),
                "description": call(token, "getMyDescription"),
                "short_description": call(token, "getMyShortDescription"),
            },
            "raw_updates": updates,
            "chats": {},
        }

    bot_entry = master_report["bots"][bot_key]
    bot_username = bot_entry["bot_username"]

    chat_info = call(token, "getChat", {"chat_id": chat_id})
    admins = call(token, "getChatAdministrators", {"chat_id": chat_id})

    discovered_users = set()
    discovered_files = set()

    try:
        cid_int = int(chat_id)
        if cid_int > 0:
            discovered_users.add(cid_int)
    except ValueError:
        pass

    for blob in (chat_info, admins, bot_entry["raw_updates"], bot_entry["bot_info"]["me"]):
        collect_ids(blob, discovered_users, discovered_files)

    chat_result = chat_info.get("result") or {}
    chat_label = (
        chat_result.get("title")
        or chat_result.get("username")
        or chat_result.get("first_name")
        or "unknown"
    )

    bot_entry["chats"][str(chat_id)] = {
        "pair_number": pair_count,
        "input_line": line_num,
        "chat_id": chat_id,
        "chat_label": chat_label,
        "info": chat_info,
        "member_count": call(token, "getChatMemberCount", {"chat_id": chat_id}),
        "administrators": admins,
        "user_profile_photos": {
            str(uid): call(token, "getUserProfilePhotos", {"user_id": uid, "limit": 10})
            for uid in sorted(discovered_users)
        },
        "resolved_members": {
            str(uid): call(token, "getChatMember", {"chat_id": chat_id, "user_id": uid})
            for uid in sorted(discovered_users)
        },
        "discovered_files": {
            fid: call(token, "getFile", {"file_id": fid})
            for fid in sorted(discovered_files)
        },
    }

    bot_ok = bot_entry["bot_info"]["me"].get("ok", False)
    chat_ok = chat_info.get("ok", False)

    master_report["total_pairs_processed"] = pair_count
    master_report["index"].append({
        "pair_number": pair_count,
        "bot_key": bot_key,
        "bot_username": bot_username,
        "chat_id": chat_id,
        "chat_label": chat_label,
        "bot_ok": bot_ok,
        "chat_ok": chat_ok,
    })

    # Write updated JSON to disk after every pair
    save_output(master_report)
    print(f"[{pair_count:03d}] {bot_key} (@{bot_username}) | chat {chat_id} ({chat_label}) -> bot_ok={bot_ok}, chat_ok={chat_ok}")

    time.sleep(0.35)

print(f"\nDone. Saved {pair_count} pairs into {OUT_FILE}")

