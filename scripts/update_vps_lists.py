#!/usr/bin/env python3
"""Fetch live in-stock VPS rankings & diffs from VPS0.cc and update Markdown, JSON & Atom XML."""

from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
DATA_DIR = ROOT / "data"
SNAPSHOT_PATH = DATA_DIR / "snapshot.json"
FEED_PATH = ROOT / "feed.xml"

BASE_URL = "https://vps0.cc"
REPO_URL = "https://github.com/e-laniakea/awesome-vps-stock"
FEED_URL = "https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/feed.xml"
SCRIPT_RAW_URL = "https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/scripts/vps0-ip-check.sh"
USER_AGENT = f"awesome-vps-stock-bot/1.1 (+{REPO_URL})"
BACKOFF_SECONDS = [3, 6, 10, 15, 22]
REQUEST_GAP_SECONDS = 1.5

FLAGS = {
    "AE": "🇦🇪", "AL": "🇦🇱", "AM": "🇦🇲", "AR": "🇦🇷", "AT": "🇦🇹",
    "AU": "🇦🇺", "BE": "🇧🇪", "BG": "🇧🇬", "BR": "🇧🇷", "CA": "🇨🇦",
    "CH": "🇨🇭", "CL": "🇨🇱", "CN": "🇨🇳", "CO": "🇨🇴", "CY": "🇨🇾",
    "CZ": "🇨🇿", "DE": "🇩🇪", "DK": "🇩🇰", "EE": "🇪🇪", "ES": "🇪🇸",
    "FI": "🇫🇮", "FR": "🇫🇷", "GB": "🇬🇧", "GH": "🇬🇭", "GR": "🇬🇷",
    "HK": "🇭🇰", "HR": "🇭🇷", "HU": "🇭🇺", "ID": "🇮🇩", "IE": "🇮🇪",
    "IL": "🇮🇱", "IN": "🇮🇳", "IS": "🇮🇸", "IT": "🇮🇹", "JP": "🇯🇵",
    "KE": "🇰🇪", "KR": "🇰🇷", "LT": "🇱🇹", "LU": "🇱🇺", "LV": "🇱🇻",
    "MD": "🇲🇩", "MK": "🇲🇰", "MO": "🇲🇴", "MX": "🇲🇽", "MY": "🇲🇾",
    "NG": "🇳🇬", "NL": "🇳🇱", "NO": "🇳🇴", "NZ": "🇳🇿", "PH": "🇵🇭",
    "PL": "🇵🇱", "PT": "🇵🇹", "RO": "🇷🇴", "RS": "🇷🇸", "RU": "🇷🇺",
    "SE": "🇸🇪", "SG": "🇸🇬", "SI": "🇸🇮", "SK": "🇸🇰", "TH": "🇹🇭",
    "TR": "🇹🇷", "TW": "🇹🇼", "UA": "🇺🇦", "UK": "🇬🇧", "US": "🇺🇸",
    "VN": "🇻🇳", "ZA": "🇿🇦",
}

COUNTRY_ZH = {
    "AE": "阿联酋", "AL": "阿尔巴尼亚", "AM": "亚美尼亚", "AR": "阿根廷", "AT": "奥地利",
    "AU": "澳大利亚", "BE": "比利时", "BG": "保加利亚", "BR": "巴西", "CA": "加拿大",
    "CH": "瑞士", "CL": "智利", "CN": "中国", "CO": "哥伦比亚", "CY": "塞浦路斯",
    "CZ": "捷克", "DE": "德国", "DK": "丹麦", "EE": "爱沙尼亚", "ES": "西班牙",
    "FI": "芬兰", "FR": "法国", "GB": "英国", "GH": "加纳", "GR": "希腊",
    "HK": "香港", "HR": "克罗地亚", "HU": "匈牙利", "ID": "印度尼西亚", "IE": "爱尔兰",
    "IL": "以色列", "IN": "印度", "IS": "冰岛", "IT": "意大利", "JP": "日本",
    "KE": "肯尼亚", "KR": "韩国", "LT": "立陶宛", "LU": "卢森堡", "LV": "拉脱维亚",
    "MD": "摩尔多瓦", "MK": "北马其顿", "MO": "澳门", "MX": "墨西哥", "MY": "马来西亚",
    "NG": "尼日利亚", "NL": "荷兰", "NO": "挪威", "NZ": "新西兰", "PH": "菲律宾",
    "PL": "波兰", "PT": "葡萄牙", "RO": "罗马尼亚", "RS": "塞尔维亚", "RU": "俄罗斯",
    "SE": "瑞典", "SG": "新加坡", "SI": "斯洛文尼亚", "SK": "斯洛伐克", "TH": "泰国",
    "TR": "土耳其", "TW": "台湾", "UA": "乌克兰", "UK": "英国", "US": "美国",
    "VN": "越南", "ZA": "南非",
}

COUNTRY_EN = {
    "AE": "UAE", "AL": "Albania", "AM": "Armenia", "AR": "Argentina", "AT": "Austria",
    "AU": "Australia", "BE": "Belgium", "BG": "Bulgaria", "BR": "Brazil", "CA": "Canada",
    "CH": "Switzerland", "CL": "Chile", "CN": "China", "CO": "Colombia", "CY": "Cyprus",
    "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "ES": "Spain",
    "FI": "Finland", "FR": "France", "GB": "UK", "GH": "Ghana", "GR": "Greece",
    "HK": "Hong Kong", "HR": "Croatia", "HU": "Hungary", "ID": "Indonesia", "IE": "Ireland",
    "IL": "Israel", "IN": "India", "IS": "Iceland", "IT": "Italy", "JP": "Japan",
    "KE": "Kenya", "KR": "South Korea", "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia",
    "MD": "Moldova", "MK": "North Macedonia", "MO": "Macau", "MX": "Mexico", "MY": "Malaysia",
    "NG": "Nigeria", "NL": "Netherlands", "NO": "Norway", "NZ": "New Zealand", "PH": "Philippines",
    "PL": "Poland", "PT": "Portugal", "RO": "Romania", "RS": "Serbia", "RU": "Russia",
    "SE": "Sweden", "SG": "Singapore", "SI": "Slovenia", "SK": "Slovakia", "TH": "Thailand",
    "TR": "Turkey", "TW": "Taiwan", "UA": "Ukraine", "UK": "UK", "US": "United States",
    "VN": "Vietnam", "ZA": "South Africa",
}

CURRENCY_SYM = {
    "USD": "$", "EUR": "€", "GBP": "£", "CNY": "¥", "RMB": "¥",
    "JPY": "JP¥", "HKD": "HK$", "TWD": "NT$", "SGD": "S$", "CAD": "CA$",
    "AUD": "A$", "KRW": "₩", "RUB": "₽", "ZAR": "R", "INR": "₹",
}

PERIOD_EN = {
    "月": "/mo", "季": "/qtr", "半年": "/6mo", "年": "/yr",
    "两年": "/2yr", "三年": "/3yr", "五年": "/5yr", "小时": "/hr",
    "天": "/day", "一次性": " once",
}

IP_TAG_EN = {
    "原生 IP": "Native IP", "家宽": "Residential", "双 ISP": "Dual-ISP",
    "广播 IP": "Broadcast IP", "仅 IPv6": "IPv6-Only", "独享 IP": "Dedicated IP",
    "独享固定 IP": "Dedicated Static IP", "固定 IP": "Static IP", "动态 IP": "Dynamic IP",
    "共享 IP": "Shared IP", "大陆优化": "CN Optimized",
}


def fmt_net_en(val: str) -> str:
    return (
        val.replace("不限流量", "Unlimited")
        .replace("不限制", "Unlimited")
        .replace("单向", "1-way")
        .replace("双向", "2-way")
        .replace("出站", "Outbound")
    )


def md_escape(text: object) -> str:
    s = str(text if text is not None else "").replace("\r", " ").replace("\n", " ").strip()
    return " ".join(s.split()).replace("|", "\\|")


def fetch_json(url: str, required: bool = True) -> dict | None:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    last_err: Exception | None = None
    for attempt in range(len(BACKOFF_SECONDS) + 1):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            last_err = exc
            if exc.code in (429, 500, 502, 503, 504) and attempt < len(BACKOFF_SECONDS):
                wait = BACKOFF_SECONDS[attempt]
                print(f"[warn] HTTP {exc.code} for {url}, retrying in {wait}s...", file=sys.stderr)
                time.sleep(wait)
                continue
            break
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            last_err = exc
            if attempt < len(BACKOFF_SECONDS):
                wait = BACKOFF_SECONDS[attempt]
                print(f"[warn] {exc} for {url}, retrying in {wait}s...", file=sys.stderr)
                time.sleep(wait)
                continue
            break
    if required:
        raise RuntimeError(f"Failed to fetch {url}: {last_err}")
    print(f"[warn] Optional endpoint failed ({url}): {last_err}", file=sys.stderr)
    return None


def fmt_num(val: float | int | None) -> str:
    if val is None:
        return "?"
    if isinstance(val, float) and val.is_integer():
        return str(int(val))
    return str(val)


def fmt_specs(item: dict, lang: str = "zh") -> str:
    parts = []
    if item.get("cpu") is not None:
        parts.append(f"{fmt_num(item['cpu'])}C")
    if item.get("ram") is not None:
        parts.append(f"{fmt_num(item['ram'])}{item.get('ramUnit') or 'GB'}")
    if item.get("disk") is not None:
        parts.append(f"{fmt_num(item['disk'])}{item.get('diskUnit') or 'GB'}")
    base = " / ".join(parts) if parts else "—"
    net = item.get("traffic") or item.get("bandwidth")
    if net:
        net_s = fmt_net_en(str(net)) if lang == "en" else str(net)
        return f"{base} · {net_s}"
    return base


def fmt_location(item: dict, lang: str = "zh") -> str:
    code = (item.get("country") or "").upper()
    flag = FLAGS.get(code, "")
    prefix = f"{flag} " if flag else ""
    if lang == "en":
        country = COUNTRY_EN.get(code, code or "Global")
        return f"{prefix}{country}".strip()
    country = COUNTRY_ZH.get(code, code or "全球")
    city = (item.get("city") or "").strip()
    if city and city != country:
        return f"{prefix}{country}·{city}".strip()
    return f"{prefix}{country}".strip()


def fmt_tags(item: dict, lang: str = "zh") -> str:
    routes = [r for r in (item.get("routes") or []) if r]
    raw_ips = [t for t in (item.get("ipTags") or []) if t and t not in ("IPv4", "IPv6")]
    ips = [IP_TAG_EN.get(t, t) for t in raw_ips] if lang == "en" else raw_ips
    combined: list[str] = []
    for tag in routes + ips:
        if tag not in combined:
            combined.append(tag)
    if not combined:
        if "仅 IPv6" in (item.get("ipTags") or []):
            return "IPv6-Only"
        return "BGP / Standard" if lang == "en" else "常规线路"
    return ", ".join(combined[:3])


def fmt_price(item: dict, lang: str = "zh") -> str:
    price = item.get("price") if item.get("price") is not None else item.get("amount")
    currency = (item.get("currency") or "").upper()
    period = item.get("period") or ""
    if not period and item.get("term"):
        period = {"annual": "年", "monthly": "月", "quarterly": "季", "semiannual": "半年"}.get(item["term"], "")
    if price is None:
        return "—"
    sym = CURRENCY_SYM.get(currency, f"{currency} " if currency else "")
    p_str = f"{float(price):.2f}".rstrip("0").rstrip(".")
    prefix = "from " if (lang == "en" and item.get("priceFrom")) else ("起 " if item.get("priceFrom") else "")
    if lang == "en":
        return f"{prefix}{sym}{p_str}{PERIOD_EN.get(period, f'/{period}' if period else '')}"
    return f"{prefix}{sym}{p_str}{f'/{period}' if period else ''}"


def fmt_monthly(item: dict, lang: str = "zh") -> str:
    m = item.get("monthlyCny")
    if not isinstance(m, (int, float)):
        return "—"
    suffix = "/mo" if lang == "en" else "/月"
    return f"**¥{m:.2f}**{suffix}"


def provider_link(item: dict) -> str:
    pid = urllib.parse.quote(str(item.get("provider") or ""))
    name = md_escape(item.get("providerName") or item.get("brand") or item.get("provider") or "Unknown")
    return f"[{name}]({BASE_URL}/providers/{pid})" if pid else name


def plan_link(item: dict, lang: str = "zh") -> str:
    if item.get("planId") or (item.get("id") and not item.get("buyPath", "").startswith("/go/deal/")):
        pid = urllib.parse.quote(str(item.get("planId") or item.get("id") or ""), safe="")
        href = f"{BASE_URL}/#overview?plan={pid}"
        label = "Live Stock" if lang == "en" else "查看实时库存"
    else:
        did = urllib.parse.quote(str(item.get("id") or ""), safe="")
        href = f"{BASE_URL}/deals?q={urllib.parse.quote(str(item.get('brand') or item.get('name') or ''), safe='')}" if did else f"{BASE_URL}/deals"
        label = "View Deal" if lang == "en" else "查看优惠"
    return f"[{label}]({href})"


def select_top50(candidates: list[dict], max_monthly_cny: float = 120.0) -> list[dict]:
    dedup: dict[str, dict] = {}
    for item in candidates:
        pid = item.get("id")
        if not pid or item.get("filterStatus") != "in":
            continue
        m = item.get("monthlyCny")
        if not isinstance(m, (int, float)) or m <= 0 or m > max_monthly_cny:
            continue
        dedup[pid] = item

    def sort_key(x: dict) -> tuple:
        ipv6_only = 1 if "仅 IPv6" in (x.get("ipTags") or []) else 0
        m = float(x.get("monthlyCny") or 999999)
        price_tier = 0 if m <= 35 else (1 if m <= 80 else 2)
        top_val = 0 if x.get("isTopValue") else 1
        pct_bucket = -int((x.get("peerPercentile") or 0) // 10)
        has_rtt = 0 if isinstance(x.get("bestRtt"), (int, float)) else 1
        return (ipv6_only, price_tier, top_val, pct_bucket, has_rtt, m)

    ordered = sorted(dedup.values(), key=sort_key)

    selected: list[dict] = []
    seen_ids: set[str] = set()
    seen_specs: set[tuple] = set()
    counts: dict[str, int] = {}

    for max_per_provider in (2, 3):
        for item in ordered:
            pid = item["id"]
            if pid in seen_ids:
                continue
            if "仅 IPv6" in (item.get("ipTags") or []) and max_per_provider < 3:
                continue
            prov = item.get("provider") or ""
            spec_sig = (prov, item.get("cpu"), item.get("ram"), round(float(item.get("monthlyCny") or 0), 2))
            if spec_sig in seen_specs and max_per_provider == 2:
                continue
            if counts.get(prov, 0) >= max_per_provider:
                continue
            selected.append(item)
            seen_ids.add(pid)
            seen_specs.add(spec_sig)
            counts[prov] = counts.get(prov, 0) + 1
            if len(selected) >= 50:
                return selected
    return selected


def build_table(items: list[dict], lang: str = "zh", limit: int | None = None) -> str:
    rows = items[:limit] if limit else items
    if not rows:
        return "_暂无满足条件的有货套餐，请前往 [VPS0.cc](https://vps0.cc/) 查看实时状态。_" if lang == "zh" else "_No matching in-stock plans right now. Check [VPS0.cc](https://vps0.cc/) for live updates._"

    header = (
        "| # | Provider | Plan | Location | Specs | Network / IP | Price | Equiv. Monthly | Action |\n"
        "| :---: | :--- | :--- | :--- | :--- | :--- | :--- | ---: | :---: |"
        if lang == "en"
        else "| # | 厂商 | 型号 | 地区 | 配置 | 线路 / IP | 原价 | 折合月付 | 实时核验 |\n"
        "| :---: | :--- | :--- | :--- | :--- | :--- | :--- | ---: | :---: |"
    )

    lines = [header]
    for idx, item in enumerate(rows, 1):
        name = md_escape(item.get("name") or "")
        if len(name) > 48:
            name = name[:45] + "..."
        rtt = f" ({item['bestRtt']}ms)" if isinstance(item.get("bestRtt"), (int, float)) else ""
        tags = md_escape(fmt_tags(item, lang) + rtt)
        lines.append(
            f"| {idx} | {provider_link(item)} | {name} | {md_escape(fmt_location(item, lang))} | "
            f"{md_escape(fmt_specs(item, lang))} | {tags} | {md_escape(fmt_price(item, lang))} | "
            f"{fmt_monthly(item, lang)} | {plan_link(item, lang)} |"
        )
    return "\n".join(lines)


def build_movers_block(
    restocks: list[dict],
    drops: list[dict],
    deals: list[dict],
    lang: str = "zh",
    limit: int = 8,
) -> str:
    lines: list[str] = []
    if restocks or drops:
        for item in drops[:limit]:
            prev_m = item.get("_prevMonthlyCny")
            curr_m = item.get("monthlyCny")
            pct = item.get("_dropPct", 0)
            name = md_escape(item.get("name") or "")
            prov = md_escape(item.get("providerName") or "")
            pid = urllib.parse.quote(str(item.get("id") or ""), safe="")
            loc = md_escape(fmt_location(item, lang))
            if lang == "en":
                lines.append(f"- **[Price Drop -{pct:.0f}%]** {prov} `{name}` ({loc}) — ¥{prev_m:.2f} -> **¥{curr_m:.2f}/mo** · [Inspect]({BASE_URL}/#overview?plan={pid})")
            else:
                lines.append(f"- **[降价 -{pct:.0f}%]** {prov} `{name}`（{loc}）— ¥{prev_m:.2f} -> **¥{curr_m:.2f}/月** · [核验库存]({BASE_URL}/#overview?plan={pid})")
        rem = max(0, limit - len(lines))
        for item in restocks[:rem]:
            name = md_escape(item.get("name") or "")
            prov = md_escape(item.get("providerName") or "")
            pid = urllib.parse.quote(str(item.get("id") or ""), safe="")
            loc = md_escape(fmt_location(item, lang))
            curr_m = item.get("monthlyCny")
            if lang == "en":
                lines.append(f"- **[Restocked]** {prov} `{name}` ({loc}) — **¥{curr_m:.2f}/mo** · [Inspect]({BASE_URL}/#overview?plan={pid})")
            else:
                lines.append(f"- **[新补货]** {prov} `{name}`（{loc}）— **¥{curr_m:.2f}/月** · [核验库存]({BASE_URL}/#overview?plan={pid})")
    if not lines and deals:
        for d in deals[:limit]:
            brand = md_escape(d.get("brand") or d.get("provider") or "")
            name = md_escape(d.get("name") or "")
            m = d.get("monthlyCny")
            price_txt = f"¥{m:.2f}/{'mo' if lang == 'en' else '月'}" if isinstance(m, (int, float)) else fmt_price(d, lang)
            q = urllib.parse.quote(str(d.get("brand") or d.get("name") or ""), safe="")
            if lang == "en":
                lines.append(f"- **[Official Deal]** {brand} `{name}` — **{price_txt}** ({fmt_price(d, 'en')}) · [View Deal]({BASE_URL}/deals?q={q})")
            else:
                lines.append(f"- **[官方特惠]** {brand} `{name}` — **{price_txt}**（原价 {fmt_price(d, 'zh')}）· [直达捡漏区]({BASE_URL}/deals?q={q})")
    if not lines:
        return "_本次采集暂无明显库存/价格异动。_" if lang == "zh" else "_No restocks or price drops detected in this run._"
    return "\n".join(lines)


def render_zh_readme(
    summary: dict,
    updated_bj: str,
    top50: list[dict],
    cn_opt: list[dict],
    native_ip: list[dict],
    budget: list[dict],
    restocks: list[dict],
    drops: list[dict],
    deals: list[dict],
) -> str:
    providers = summary.get("providers", 144)
    plans = summary.get("plans", 8400)
    available = summary.get("available", len(top50))

    return f"""# Awesome VPS Stock

[English](./README_EN.md) · [实时看板](https://vps0.cc/) · [捡漏区](https://vps0.cc/deals) · [IP 查询](https://vps0.cc/ipcheck) · [线路测评](https://vps0.cc/reviews) · [技术教程](https://vps0.cc/guides) · [Atom RSS](./feed.xml)

[![Auto Update]({REPO_URL}/actions/workflows/update-vps-stock.yml/badge.svg)]({REPO_URL}/actions/workflows/update-vps-stock.yml)
![Providers](https://img.shields.io/badge/Providers-{providers}-1d4ed8?style=flat-square)
![Plans](https://img.shields.io/badge/Plans-{plans}-0f766e?style=flat-square)
![In Stock](https://img.shields.io/badge/In%20Stock-{available}-15803d?style=flat-square)
![Updated](https://img.shields.io/badge/Updated-{urllib.parse.quote(updated_bj.replace('-', '--'))}-475569?style=flat-square)

每 12 小时从 [VPS0.cc](https://vps0.cc/) 同步全球 **{providers} 家厂商、{plans} 款官方套餐** 的在售状态与汇率，按等效人民币月付（年付 ÷ 12、小时 × 730）整理有货榜单、异动记录与 IP 检测脚本。

- **最后更新**：`{updated_bj}`（UTC+8）
- **当前全站有货**：`{available}` 款
- **主站与本仓库分工**：主站 [VPS0.cc](https://vps0.cc/) 提供分钟级轮询筛选、价格曲线、实测延迟与浏览器补货通知；本仓库提供定时归档、异动 Diff、`data/snapshot.json`、[Atom 订阅](./feed.xml) 与终端脚本。

---

## 今日异动（补货 / 降价 / 官网特惠）

> 完整异动与当前特惠列表：[docs/daily-movers.md](./docs/daily-movers.md) ｜ RSS 订阅地址：`{FEED_URL}`

{build_movers_block(restocks, drops, deals, "zh", limit=8)}

---

## Top 50 性价比有货榜（月付 ≤ ¥120）

> 仅保留 `in-stock` 且等效月付 `≤ ¥120` 的常规高性价比套餐，同厂商最多展示 2 款（高配大机请前往 [VPS0.cc](https://vps0.cc/) 按配置筛选）。

{build_table(top50, "zh")}

---

## 分类榜单

- **三网优化线路（CN2 GIA / AS9929 / CMIN2 / HiNet）Top 30**：[docs/cn-optimized.md](./docs/cn-optimized.md) · [在线筛选](https://vps0.cc/vps/cn2-gia)
- **原生 IP / 家宽住宅 IP Top 30**（跨境与流媒体兼容性更佳）：[docs/native-ip.md](./docs/native-ip.md) · [在线筛选](https://vps0.cc/vps/native-ip)
- **入门低价（月均 ≤ ¥35）Top 30**：[docs/budget-vps.md](./docs/budget-vps.md) · [捡漏区](https://vps0.cc/deals)
- **按地区直达（JP / HK / US / SG）**：[docs/regions.md](./docs/regions.md) · [日本](https://vps0.cc/vps/jp) · [香港](https://vps0.cc/vps/hk) · [美国](https://vps0.cc/vps/us) · [新加坡](https://vps0.cc/vps/sg)

### 三网优化线路 Top 10 速览

{build_table(cn_opt, "zh", limit=10)}

### 月均 ≤ ¥35 性价比 Top 10 速览

{build_table(budget, "zh", limit=10)}

---

## 命令行一键查 IP 纯净度

新购 VPS 连上 SSH 后直接执行，返回公网 IP 风险评分、原生/广播识别、RBL 黑名单命中及分享链接（零第三方依赖）：

```bash
bash <(curl -fsSL {SCRIPT_RAW_URL})
```

可选参数：`[IP|域名|ASN]`、`--md`（输出可直接贴到论坛/Issues 的 Markdown）、`--json`。完整可视化体检与 5 节点 Ping：[vps0.cc/ipcheck](https://vps0.cc/ipcheck)。

---

## Fork 自建定时盯盘（免费 GitHub Actions）

无需服务器：Fork 本仓库，修改 [`.github/workflows/watch-my-vps.yml`](./.github/workflows/watch-my-vps.yml) 中取消注释 `schedule` 并设置条件，即可每小时自动调用 `VPS0.cc` 公开 API 监控目标机型有货状态：

1. 在仓库 **Settings -> Variables -> Actions** 添加筛选条件：`WATCH_REGION`（如 `JP`）、`WATCH_MAX_CNY`（如 `35`）、`WATCH_ROUTE`（如 `CN2 GIA`）或 `WATCH_QUERY`。
2. 在 **Settings -> Secrets -> Actions** 按需添加 `WEBHOOK_URL`（支持飞书 / 钉钉 / Discord / Bark / Server酱 / 通用 Webhook），即可接收推送。

---

## 数据、RSS 订阅与参与维护

- **结构化数据**：[`data/snapshot.json`](./data/snapshot.json) ｜ **Atom 订阅**：[`feed.xml`](./feed.xml)
- **提交漏收录厂商**：[Submit Provider Issue]({REPO_URL}/issues/new?template=submit-provider.yml)
- **提交实测 / 路由报告**：[Benchmark Report Issue]({REPO_URL}/issues/new?template=benchmark-report.yml)
- **交流与选型讨论**：[GitHub Discussions]({REPO_URL}/discussions)

数据自动同步自 [VPS0.cc](https://vps0.cc/)，价格与库存以各厂商官网结账页为准。
"""


def render_en_readme(
    summary: dict,
    updated_utc: str,
    top50: list[dict],
    cn_opt: list[dict],
    native_ip: list[dict],
    budget: list[dict],
    restocks: list[dict],
    drops: list[dict],
    deals: list[dict],
) -> str:
    providers = summary.get("providers", 144)
    plans = summary.get("plans", 8400)
    available = summary.get("available", len(top50))

    return f"""# Awesome VPS Stock

[中文](./README.md) · [Live Dashboard](https://vps0.cc/) · [Deals](https://vps0.cc/deals) · [IP Check](https://vps0.cc/ipcheck) · [Route Reviews](https://vps0.cc/reviews) · [Atom RSS](./feed.xml)

[![Auto Update]({REPO_URL}/actions/workflows/update-vps-stock.yml/badge.svg)]({REPO_URL}/actions/workflows/update-vps-stock.yml)
![Providers](https://img.shields.io/badge/Providers-{providers}-1d4ed8?style=flat-square)
![Plans](https://img.shields.io/badge/Plans-{plans}-0f766e?style=flat-square)
![In Stock](https://img.shields.io/badge/In%20Stock-{available}-15803d?style=flat-square)
![Updated](https://img.shields.io/badge/Updated-{urllib.parse.quote(updated_utc.replace('-', '--'))}-475569?style=flat-square)

Twice-daily snapshot of verified `in-stock` VPS plans across **{providers} providers ({plans} plans)** from [VPS0.cc](https://vps0.cc/), normalized to equivalent monthly CNY (`annual / 12`, `hourly * 730`).

- **Last Updated**: `{updated_utc}` (UTC)
- **Currently In Stock**: `{available}` plans
- **Use [VPS0.cc](https://vps0.cc/)** for minute-by-minute live polling, interactive filters, price history, and browser/Telegram alerts. Use this repo for daily diffs, RSS feeds, [`data/snapshot.json`](./data/snapshot.json), CLI diagnostics, and forkable GitHub Actions watchers.

---

## Daily Movers (Restocks / Price Drops / Deals)

> Full log: [docs/daily-movers.md](./docs/daily-movers.md) · Atom Feed: `{FEED_URL}`

{build_movers_block(restocks, drops, deals, "en", limit=8)}

---

## Top 50 Best-Value In-Stock Plans (<= ¥120/mo)

> Filtered to verified `in-stock` mainstream plans (`<= ¥120/mo` equivalent), capped at 2 plans per provider.

{build_table(top50, "en")}

---

## Curated Lists

- **China-Optimized Routes (CN2 GIA / AS9929 / CMIN2 / HiNet)**: [docs/cn-optimized.md](./docs/cn-optimized.md) · [Live](https://vps0.cc/vps/cn2-gia)
- **Native / Residential IP**: [docs/native-ip.md](./docs/native-ip.md) · [Live](https://vps0.cc/vps/native-ip)
- **Budget Picks (<= ¥35 / ~$5/mo)**: [docs/budget-vps.md](./docs/budget-vps.md) · [Live Deals](https://vps0.cc/deals)
- **Regional Picks (JP / HK / US / SG)**: [docs/regions.md](./docs/regions.md)

### Native / Residential IP Top 10 Preview

{build_table(native_ip, "en", limit=10)}

---

## One-Line CLI IP Purity Check

Run directly over SSH on any Linux VPS (checks IP risk score, native/broadcast status, RBL hits, Claude/OpenAI region):

```bash
bash <(curl -fsSL {SCRIPT_RAW_URL})
```

Supports `[ip|domain|asn]`, `--md`, and `--json`. Visual card & 5-region live ping: [vps0.cc/ipcheck](https://vps0.cc/ipcheck).

---

## Forkable Stock Watcher (Free GitHub Actions)

Fork this repo, uncomment `schedule` in [`.github/workflows/watch-my-vps.yml`](./.github/workflows/watch-my-vps.yml), set `WATCH_REGION` / `WATCH_MAX_CNY` / `WATCH_QUERY` repository variables, and optionally set `WEBHOOK_URL` or `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID` secrets.

---

## Contribute

- [Submit Missing Provider]({REPO_URL}/issues/new?template=submit-provider.yml)
- [Submit Benchmark / IP Report]({REPO_URL}/issues/new?template=benchmark-report.yml)
- [Discussions]({REPO_URL}/discussions) · [Telegram Community](https://t.me/+EPmM0bqTmSJkNDk1)
"""


def render_subpage(title: str, subtitle: str, live_links: str, items: list[dict], updated_bj: str) -> str:
    return f"""# {title}

[返回总榜 README](../README.md) · [VPS0.cc 实时看板](https://vps0.cc/) · {live_links}

> 更新时间：`{updated_bj}`（UTC+8）｜ 收录数量：`{len(items)}` 款

{subtitle}

{build_table(items, "zh")}
"""


def render_movers_page(restocks: list[dict], drops: list[dict], deals: list[dict], updated_bj: str) -> str:
    parts = [
        "# 今日库存与价格异动",
        "",
        "[返回总榜 README](../README.md) · [VPS0.cc 捡漏区](https://vps0.cc/deals) · [Atom RSS](../feed.xml)",
        "",
        f"> 更新时间：`{updated_bj}`（UTC+8）",
        "",
        "## 新补货 & 降价机型",
        "",
        build_movers_block(restocks, drops, [], "zh", limit=15) if (restocks or drops) else "_本次对比上一轮快照暂无新增补货或 ≥5% 降价机型。_",
        "",
        "## 当前官网特惠（Deals）",
        "",
        build_table(deals, "zh", limit=20) if deals else "_暂无特惠数据。_",
        "",
    ]
    return "\n".join(parts)


def render_regions_page(regions_map: dict[str, list[dict]], updated_bj: str) -> str:
    sections = []
    meta = [
        ("JP", "🇯🇵 日本 Japan", "https://vps0.cc/vps/jp"),
        ("HK", "🇭🇰 香港 Hong Kong", "https://vps0.cc/vps/hk"),
        ("US", "🇺🇸 美国 United States", "https://vps0.cc/vps/us"),
        ("SG", "🇸🇬 新加坡 Singapore", "https://vps0.cc/vps/sg"),
    ]
    for code, heading, url in meta:
        items = regions_map.get(code, [])
        sections.append(f"## {heading}\n\n实时筛选：[{url}]({url})\n\n{build_table(items, 'zh', limit=15)}\n")
    body = "\n".join(sections)
    return f"""# 热门地区有货 VPS 精选（JP / HK / US / SG）

[返回总榜 README](../README.md) · [VPS0.cc 实时看板](https://vps0.cc/) · [捡漏区](https://vps0.cc/deals)

> 更新时间：`{updated_bj}`（UTC+8）

{body}"""


def build_atom_feed(feed_history: list[dict], updated_iso: str) -> str:
    entries = []
    for ev in feed_history[:14]:
        eid = xml_escape(ev["id"])
        title = xml_escape(ev["title"])
        link = xml_escape(ev.get("link") or BASE_URL)
        updated = xml_escape(ev["updated"])
        summary_html = xml_escape(ev["summary"])
        entries.append(
            f"""  <entry>
    <id>{eid}</id>
    <title>{title}</title>
    <link href="{link}"/>
    <updated>{updated}</updated>
    <content type="html">{summary_html}</content>
  </entry>"""
        )
    entries_xml = "\n".join(entries)
    return f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <id>{xml_escape(REPO_URL)}</id>
  <title>Awesome VPS Stock · 补货、降价与每日榜单</title>
  <subtitle>Automated in-stock VPS rankings, restocks, and price drops from VPS0.cc</subtitle>
  <link href="{xml_escape(FEED_URL)}" rel="self"/>
  <link href="{xml_escape(BASE_URL)}"/>
  <updated>{xml_escape(updated_iso)}</updated>
  <author><name>VPS0.cc</name></author>
{entries_xml}
</feed>
"""


def compact_record(item: dict) -> dict:
    return {
        "id": item.get("id"),
        "provider": item.get("provider"),
        "providerName": item.get("providerName"),
        "name": item.get("name"),
        "country": item.get("country"),
        "city": item.get("city"),
        "monthlyCny": item.get("monthlyCny"),
        "price": item.get("price"),
        "currency": item.get("currency"),
        "period": item.get("period"),
        "priceFrom": item.get("priceFrom"),
        "isTopValue": bool(item.get("isTopValue")),
        "filterStatus": item.get("filterStatus"),
    }


def extract_prev_index(prev: dict) -> dict[str, dict]:
    idx = dict(prev.get("trackedIndex") or {})
    if idx:
        return idx
    for bucket in (
        prev.get("top50") or [],
        prev.get("cnOptimized") or [],
        prev.get("nativeIp") or [],
        prev.get("budget") or [],
        *[v for v in (prev.get("regions") or {}).values() if isinstance(v, list)],
    ):
        for item in bucket:
            if isinstance(item, dict) and item.get("id"):
                idx[item["id"]] = compact_record(item)
    return idx


def compute_diffs(prev_idx: dict[str, dict], curr_items: list[dict]) -> tuple[list[dict], list[dict], dict[str, dict]]:
    curr_idx: dict[str, dict] = {}
    restocks: list[dict] = []
    drops: list[dict] = []
    for item in curr_items:
        pid = item.get("id")
        if not pid or pid in curr_idx:
            continue
        curr_idx[pid] = compact_record(item)
        if item.get("filterStatus") != "in" or not isinstance(item.get("monthlyCny"), (int, float)):
            continue
        prev_row = prev_idx.get(pid)
        if not prev_row or prev_row.get("filterStatus") != "in":
            if prev_idx:  # only emit restocks when previous snapshot exists
                restocks.append(item)
            continue
        pm = prev_row.get("monthlyCny")
        cm = float(item["monthlyCny"])
        if isinstance(pm, (int, float)) and pm > 0 and (pm - cm) >= 1.0 and (pm - cm) / pm >= 0.05:
            enriched = dict(item)
            enriched["_prevMonthlyCny"] = float(pm)
            enriched["_dropPct"] = (pm - cm) / pm * 100.0
            drops.append(enriched)

    restocks.sort(key=lambda x: (0 if x.get("isTopValue") else 1, float(x.get("monthlyCny") or 999999)))
    drops.sort(key=lambda x: (-x.get("_dropPct", 0), float(x.get("monthlyCny") or 999999)))
    return restocks[:15], drops[:15], curr_idx


def load_previous_snapshot() -> dict:
    if SNAPSHOT_PATH.exists():
        try:
            return json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def main() -> int:
    prev = load_previous_snapshot()
    candidates: list[dict] = []
    summary: dict = {}

    primary_urls = [
        f"{BASE_URL}/api/stock?status=in&sort=value-desc&page=1&pageSize=50",
        f"{BASE_URL}/api/stock?status=in&sort=value-desc&page=2&pageSize=50",
        f"{BASE_URL}/api/stock?status=in&sort=monthly&page=1&pageSize=50",
        f"{BASE_URL}/api/stock?status=in&sort=default&page=1&pageSize=50",
    ]
    for idx, url in enumerate(primary_urls):
        if idx > 0:
            time.sleep(REQUEST_GAP_SECONDS)
        data = fetch_json(url, required=True)
        if data:
            summary = data.get("summary") or summary
            candidates.extend(data.get("items") or [])

    top50 = select_top50(candidates, max_monthly_cny=120.0)
    if len(top50) < 15:
        print(f"[error] Too few valid in-stock items ({len(top50)}); aborting without overwriting.", file=sys.stderr)
        return 1

    time.sleep(REQUEST_GAP_SECONDS)
    cn_data = fetch_json(f"{BASE_URL}/api/stock?status=in&preset=cn-opt&sort=default&page=1&pageSize=30", required=False)
    if not cn_data or not cn_data.get("items"):
        time.sleep(REQUEST_GAP_SECONDS)
        cn_data = fetch_json(f"{BASE_URL}/api/stock?status=in&route=CN2%20GIA&sort=default&page=1&pageSize=30", required=False)
    cn_opt = (cn_data or {}).get("items") or prev.get("cnOptimized") or []

    time.sleep(REQUEST_GAP_SECONDS)
    native_data = fetch_json(f"{BASE_URL}/api/stock?status=in&preset=native-ip&sort=monthly&page=1&pageSize=30", required=False)
    native_ip = (native_data or {}).get("items") or prev.get("nativeIp") or []

    time.sleep(REQUEST_GAP_SECONDS)
    budget_data = fetch_json(f"{BASE_URL}/api/stock?status=in&budget=35&sort=default&page=1&pageSize=30", required=False)
    budget = (budget_data or {}).get("items") or prev.get("budget") or []

    time.sleep(REQUEST_GAP_SECONDS)
    deals_data = fetch_json(f"{BASE_URL}/api/deals?page=1&pageSize=20", required=False)
    deals = (deals_data or {}).get("items") or prev.get("deals") or []

    regions_map: dict[str, list[dict]] = {}
    for code in ("JP", "HK", "US", "SG"):
        time.sleep(REQUEST_GAP_SECONDS)
        reg_data = fetch_json(f"{BASE_URL}/api/stock?status=in&region={code}&sort=default&page=1&pageSize=15", required=False)
        if reg_data and reg_data.get("items"):
            regions_map[code] = reg_data["items"]
        else:
            local_match = [x for x in candidates if (x.get("country") or "").upper() == code][:15]
            regions_map[code] = local_match or (prev.get("regions") or {}).get(code) or []

    all_observed = candidates + cn_opt + native_ip + budget + [it for lst in regions_map.values() for it in lst]
    prev_idx = extract_prev_index(prev)
    restocks, drops, curr_idx = compute_diffs(prev_idx, all_observed)

    now_utc = datetime.now(timezone.utc)
    now_iso = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    now_bj = now_utc.astimezone(timezone(timedelta(hours=8)))
    updated_bj = now_bj.strftime("%Y-%m-%d %H:%M")
    updated_utc = now_utc.strftime("%Y-%m-%d %H:%M")

    # Build Atom feed entry for this run
    top3_text = " | ".join(
        f"{x.get('providerName')} {x.get('name')} (¥{x.get('monthlyCny'):.2f}/月)"
        for x in top50[:3]
    )
    summary_lines = []
    if drops:
        summary_lines.append("<h4>降价机型</h4><ul>" + "".join(
            f"<li>{xml_escape(str(d.get('providerName')))} {xml_escape(str(d.get('name')))}: ¥{d['_prevMonthlyCny']:.2f} -&gt; ¥{d['monthlyCny']:.2f}/月 (-{d['_dropPct']:.0f}%)</li>"
            for d in drops[:5]
        ) + "</ul>")
    if restocks:
        summary_lines.append("<h4>新补货</h4><ul>" + "".join(
            f"<li>{xml_escape(str(r.get('providerName')))} {xml_escape(str(r.get('name')))}: ¥{r.get('monthlyCny'):.2f}/月</li>"
            for r in restocks[:5]
        ) + "</ul>")
    if not summary_lines and deals:
        summary_lines.append("<h4>当前特惠</h4><ul>" + "".join(
            f"<li>{xml_escape(str(d.get('brand') or d.get('provider')))} {xml_escape(str(d.get('name')))} ({xml_escape(fmt_price(d, 'zh'))})</li>"
            for d in deals[:5]
        ) + "</ul>")
    summary_lines.append(f"<p>Top 3: {xml_escape(top3_text)}</p>")

    entry_id = f"urn:vps0:snapshot:{now_utc.strftime('%Y-%m-%d-%H')}"
    title_tag = (
        f"[VPS0] {updated_bj} 异动：降价 {len(drops)} / 补货 {len(restocks)}"
        if (drops or restocks)
        else f"[VPS0] {updated_bj} 榜单快照：全站 {summary.get('available', len(top50))} 款有货"
    )
    new_entry = {
        "id": entry_id,
        "title": title_tag,
        "link": f"{REPO_URL}/blob/main/docs/daily-movers.md",
        "updated": now_iso,
        "summary": "".join(summary_lines),
    }
    prev_history = [h for h in (prev.get("feedHistory") or []) if h.get("id") != entry_id]
    feed_history = ([new_entry] + prev_history)[:14]

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    (ROOT / "README.md").write_text(
        render_zh_readme(summary, updated_bj, top50, cn_opt, native_ip, budget, restocks, drops, deals),
        encoding="utf-8",
    )
    (ROOT / "README_EN.md").write_text(
        render_en_readme(summary, updated_utc, top50, cn_opt, native_ip, budget, restocks, drops, deals),
        encoding="utf-8",
    )
    (DOCS_DIR / "daily-movers.md").write_text(
        render_movers_page(restocks, drops, deals, updated_bj),
        encoding="utf-8",
    )
    (DOCS_DIR / "cn-optimized.md").write_text(
        render_subpage(
            "三网优化线路有货 VPS Top 30（CN2 GIA / AS9929 / CMIN2 / HiNet）",
            "实时筛选中国大陆方向直连/回程优化且当前有货的 VPS 套餐，含实测延迟参考。",
            "[CN2 GIA](https://vps0.cc/vps/cn2-gia) · [AS9929](https://vps0.cc/vps/as9929) · [CMIN2](https://vps0.cc/vps/cmin2) · [台湾 HiNet](https://vps0.cc/vps/tw-hinet)",
            cn_opt[:30],
            updated_bj,
        ),
        encoding="utf-8",
    )
    (DOCS_DIR / "native-ip.md").write_text(
        render_subpage(
            "原生 IP / 住宅家宽有货 VPS Top 30",
            "实时筛选自带原生 IP、双 ISP 或住宅家宽标签的在售套餐，适合跨境业务、流媒体及对 IP 归属要求较高的场景。购买前可前往 [VPS0.cc/ipcheck](https://vps0.cc/ipcheck) 核验 IP 纯净度。",
            "[原生/家宽专题](https://vps0.cc/vps/native-ip) · [IP 纯净度查询](https://vps0.cc/ipcheck)",
            native_ip[:30],
            updated_bj,
        ),
        encoding="utf-8",
    )
    (DOCS_DIR / "budget-vps.md").write_text(
        render_subpage(
            "入门低价有货 VPS Top 30（折合月付 ≤ ¥35）",
            "全周期折算等效月付不超过 ¥35 的实时有货套餐。",
            "[VPS0.cc 捡漏区](https://vps0.cc/deals)",
            budget[:30],
            updated_bj,
        ),
        encoding="utf-8",
    )
    (DOCS_DIR / "regions.md").write_text(
        render_regions_page(regions_map, updated_bj),
        encoding="utf-8",
    )
    FEED_PATH.write_text(build_atom_feed(feed_history, now_iso), encoding="utf-8")

    snapshot = {
        "generatedAt": now_utc.isoformat(),
        "source": BASE_URL,
        "summary": summary,
        "top50": top50,
        "cnOptimized": cn_opt[:30],
        "nativeIp": native_ip[:30],
        "budget": budget[:30],
        "deals": deals[:20],
        "regions": regions_map,
        "movers": {
            "restocks": [compact_record(x) for x in restocks],
            "priceDrops": [
                {**compact_record(x), "prevMonthlyCny": x["_prevMonthlyCny"], "dropPct": round(x["_dropPct"], 1)}
                for x in drops
            ],
        },
        "trackedIndex": curr_idx,
        "feedHistory": feed_history,
    }
    SNAPSHOT_PATH.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(
        f"Updated successfully: top50={len(top50)}, restocks={len(restocks)}, drops={len(drops)}, "
        f"deals={len(deals)}, available={summary.get('available')}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
