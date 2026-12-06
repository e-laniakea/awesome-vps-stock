#!/usr/bin/env python3
"""Query VPS0.cc public stock API by filter criteria and optionally send webhook notifications."""

from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

BASE_URL = "https://vps0.cc"
USER_AGENT = "awesome-vps-stock-watcher/1.0 (+https://github.com/e-laniakea/awesome-vps-stock)"


def env_str(name: str, default: str = "") -> str:
    return (os.environ.get(name) or default).strip()


def fetch_stock() -> list[dict]:
    params: dict[str, str] = {
        "status": "in",
        "sort": "monthly",
        "page": "1",
        "pageSize": "30",
    }
    if env_str("WATCH_REGION"):
        params["region"] = env_str("WATCH_REGION").upper()
    if env_str("WATCH_ROUTE"):
        params["route"] = env_str("WATCH_ROUTE")
    if env_str("WATCH_PRESET"):
        params["preset"] = env_str("WATCH_PRESET")
    if env_str("WATCH_MAX_CNY"):
        params["budget"] = env_str("WATCH_MAX_CNY")
    if env_str("WATCH_QUERY"):
        params["q"] = env_str("WATCH_QUERY")

    url = f"{BASE_URL}/api/stock?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    items = data.get("items") or []

    max_cny_raw = env_str("WATCH_MAX_CNY")
    if max_cny_raw:
        try:
            cap = float(max_cny_raw)
            items = [x for x in items if isinstance(x.get("monthlyCny"), (int, float)) and x["monthlyCny"] <= cap]
        except ValueError:
            pass
    return items


def format_message(items: list[dict]) -> str:
    top = items[:10]
    lines = [f"VPS0.cc 匹配有货套餐（共 {len(items)} 款，展示前 {len(top)} 款）："]
    for idx, x in enumerate(top, 1):
        prov = x.get("providerName") or x.get("provider") or "Unknown"
        name = x.get("name") or ""
        loc = x.get("country") or ""
        if x.get("city"):
            loc = f"{loc}/{x['city']}"
        m = x.get("monthlyCny")
        price = f"¥{m:.2f}/月" if isinstance(m, (int, float)) else "—"
        pid = urllib.parse.quote(str(x.get("id") or ""), safe="")
        lines.append(f"{idx}. [{prov}] {name} ({loc}) - {price} | {BASE_URL}/#overview?plan={pid}")
    return "\n".join(lines)


def send_webhook(url: str, title: str, text: str) -> None:
    low = url.lower()
    if "open.feishu.cn" in low or "open.larksuite.com" in low:
        payload = {"msg_type": "text", "content": {"text": f"{title}\n{text}"}}
    elif "oapi.dingtalk.com" in low:
        payload = {"msg_type": "text", "text": {"content": f"{title}\n{text}"}}
    elif "discord.com/api/webhooks" in low:
        payload = {"content": f"**{title}**\n{text}"[:1900]}
    elif "api.day.app" in low:
        payload = {"title": title, "body": text, "url": BASE_URL}
    elif "sctapi.ftqq.com" in low:
        payload = {"title": title, "desp": text}
    else:
        payload = {"title": title, "text": text, "content": f"{title}\n{text}"}

    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json", "User-Agent": USER_AGENT},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        print(f"Webhook delivered: HTTP {resp.status}")


def send_telegram(token: str, chat_id: str, text: str) -> None:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = json.dumps(
        {"chat_id": chat_id, "text": text[:3900], "disable_web_page_preview": True},
        ensure_ascii=False,
    ).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json", "User-Agent": USER_AGENT},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        print(f"Telegram delivered: HTTP {resp.status}")


def main() -> int:
    items = fetch_stock()
    if not items:
        print("No matching in-stock VPS plans right now.")
        return 0

    msg = format_message(items)
    print(msg)

    summary_file = env_str("GITHUB_STEP_SUMMARY")
    if summary_file:
        md_lines = [
            f"### 匹配有货套餐（共 {len(items)} 款）",
            "",
            "| # | 厂商 | 型号 | 地区 | 折合月付 | 链接 |",
            "| :---: | :--- | :--- | :--- | ---: | :---: |",
        ]
        for idx, x in enumerate(items[:15], 1):
            pid = urllib.parse.quote(str(x.get("id") or ""), safe="")
            m = f"¥{x['monthlyCny']:.2f}" if isinstance(x.get("monthlyCny"), (int, float)) else "—"
            md_lines.append(
                f"| {idx} | {x.get('providerName')} | {x.get('name')} | {x.get('country') or ''} | {m} | [查看]({BASE_URL}/#overview?plan={pid}) |"
            )
        Path(summary_file).write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    webhook = env_str("WEBHOOK_URL")
    if webhook:
        send_webhook(webhook, "VPS0.cc 有货匹配提醒", msg)

    tg_token = env_str("TELEGRAM_BOT_TOKEN")
    tg_chat = env_str("TELEGRAM_CHAT_ID")
    if tg_token and tg_chat:
        send_telegram(tg_token, tg_chat, msg)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
