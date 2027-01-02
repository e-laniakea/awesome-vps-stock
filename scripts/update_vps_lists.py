#!/usr/bin/env python3
"""Fetch live in-stock VPS rankings & diffs from VPS0.cc and update Markdown, JSON & Atom XML."""

from __future__ import annotations

import json
import re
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
USER_AGENT = f"awesome-vps-stock-bot/1.2 (+{REPO_URL})"
BACKOFF_SECONDS = [3, 6, 10, 15, 22]
REQUEST_GAP_SECONDS = 1.5

COUNTRY_ZH = {
    "AE": "阿联酋", "AL": "阿尔巴尼亚", "AM": "亚美尼亚", "AR": "阿根廷", "AT": "奥地利",
    "AU": "澳大利亚", "BE": "比利时", "BG": "保加利亚", "BR": "巴西", "CA": "加拿大",
    "CH": "瑞士", "CL": "智利", "CN": "中国", "CO": "哥伦比亚", "CY": "塞浦路斯",
    "CZ": "捷克", "DE": "德国", "DK": "丹麦", "EE": "爱沙尼亚", "ES": "西班牙",
    "FI": "芬兰", "FR": "法国", "GB": "英国", "GH": "加纳", "GR": "希腊",
    "HK": "香港", "HR": "克罗地亚", "HU": "匈牙利", "ID": "印尼", "IE": "爱尔兰",
    "IL": "以色列", "IN": "印度", "IS": "冰岛", "IT": "意大利", "JP": "日本",
    "KE": "肯尼亚", "KR": "韩国", "LT": "立陶宛", "LU": "卢森堡", "LV": "拉脱维亚",
    "MD": "摩尔多瓦", "MK": "北马其顿", "MO": "澳门", "MX": "墨西哥", "MY": "马来",
    "NG": "尼日利亚", "NL": "荷兰", "NO": "挪威", "NZ": "新西兰", "PH": "菲律宾",
    "PL": "波兰", "PT": "葡萄牙", "RO": "罗马尼亚", "RS": "塞尔维亚", "RU": "俄罗斯",
    "SE": "瑞典", "SG": "新加坡", "SI": "斯洛文尼亚", "SK": "斯洛伐克", "TH": "泰国",
    "TR": "土耳其", "TW": "台湾", "UA": "乌克兰", "UK": "英国", "US": "美国",
    "VN": "越南", "ZA": "南非",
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
    "原生 IP": "Native IP", "家宽": "Residential", "住宅 / 家宽": "Residential",
    "双 ISP": "Dual-ISP", "广播 IP": "Broadcast", "仅 IPv6": "IPv6-Only",
    "独享 IP": "Ded. IP", "独享固定 IP": "Static IP", "固定 IP": "Static IP",
    "动态 IP": "Dynamic IP", "共享 IP": "Shared IP", "大陆优化": "CN Opt",
}


def md_escape(text: object) -> str:
    s = str(text if text is not None else "").replace("\r", " ").replace("\n", " ").strip()
    return " ".join(s.split()).replace("|", "\\|")


def code_safe(text: object, limit: int = 38) -> str:
    s = " ".join(str(text if text is not None else "").replace("\r", " ").replace("\n", " ").split())
    return truncate(s.replace("`", "'"), limit)


def truncate(text: str, limit: int) -> str:
    s = text.strip()
    if len(s) <= limit:
        return s
    return s[: max(1, limit - 1)].rstrip() + "…"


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


def clean_net(val: str, lang: str = "zh") -> str:
    s = str(val or "").strip()
    for noise in (
        "Higher direction",
        "Outgoing Transfer Limit",
        "Traffic*",
        "Traffic",
        "Transfer",
        "Outbound",
        "出站",
    ):
        s = re.sub(re.escape(noise), "", s, flags=re.IGNORECASE)
    s = s.replace("*", "").strip()
    if lang == "en":
        s = (
            s.replace("不限流量", "Unl.")
            .replace("不限制", "Unl.")
            .replace("不限", "Unl.")
            .replace("单向", "1-way")
            .replace("双向", "2-way")
            .replace("/月", "/mo")
            .replace("/年", "/yr")
        )
        s = re.sub(r"\bunlimited\b", "Unl.", s, flags=re.IGNORECASE)
    else:
        s = s.replace("不限流量", "不限").replace("不限制", "不限")
        s = re.sub(r"\bunlimited\b", "不限", s, flags=re.IGNORECASE)
    s = " ".join(s.split())
    return truncate(s, 12) if s else ""


def fmt_specs(item: dict, lang: str = "zh") -> str:
    parts = []
    if item.get("cpu") is not None:
        parts.append(f"{fmt_num(item['cpu'])}C")
    if item.get("ram") is not None:
        unit = (item.get("ramUnit") or "GB").replace("GB", "G").replace("GiB", "G")
        parts.append(f"{fmt_num(item['ram'])}{unit}")
    if item.get("disk") is not None:
        unit = (item.get("diskUnit") or "GB").replace("GB", "G").replace("GiB", "G")
        parts.append(f"{fmt_num(item['disk'])}{unit}")
    base = " ".join(parts) if parts else "—"
    net_raw = item.get("traffic") or item.get("bandwidth")
    net = clean_net(str(net_raw), lang) if net_raw else ""
    return f"{base} · {net}" if net else base


def fmt_location(item: dict, lang: str = "zh") -> str:
    code = (item.get("country") or "").upper()
    city = (item.get("city") or "").strip()
    if lang == "en":
        if city and re.fullmatch(r"[A-Za-z0-9 .-]+", city) and city.upper() != code:
            return truncate(f"{code} · {city}" if code else city, 18)
        return code or "Global"
    country = COUNTRY_ZH.get(code, code or "全球")
    if city and city != country:
        return truncate(f"{country}·{city}", 12)
    return country


def fmt_tags(item: dict, lang: str = "zh") -> str:
    raw_routes = [r for r in (item.get("routes") or []) if r]
    raw_ips = [t for t in (item.get("ipTags") or []) if t and t not in ("IPv4", "IPv6")]
    if lang == "en":
        routes = [IP_TAG_EN.get(r, r) for r in raw_routes]
        ips = [IP_TAG_EN.get(t, t) for t in raw_ips]
    else:
        routes = raw_routes
        ips = raw_ips
    combined: list[str] = []
    for tag in routes + ips:
        if tag not in combined:
            combined.append(tag)
    parts = combined[:2]
    rtt = item.get("bestRtt")
    if isinstance(rtt, (int, float)):
        parts.append(f"{int(round(rtt))}ms")
    return " · ".join(parts) if parts else "—"


def fmt_price(item: dict, lang: str = "zh") -> str:
    price = item.get("price") if item.get("price") is not None else item.get("amount")
    currency = (item.get("currency") or "").upper()
    period = item.get("period") or ""
    term = item.get("term") or ""
    if not period and term:
        period = {
            "annual": "年",
            "monthly": "月",
            "quarterly": "季",
            "semiannual": "半年",
            "recurring": "月",
            "intro": "月(首期)",
        }.get(term, "")
    if price is None:
        return "—"
    sym = CURRENCY_SYM.get(currency, f"{currency} " if currency else "")
    val = float(price)
    if 0 < val < 0.01:
        p_str = f"{val:.4f}".rstrip("0").rstrip(".")
        if not p_str or p_str == "0":
            p_str = f"{val:.6f}".rstrip("0").rstrip(".")
    else:
        p_str = f"{val:.2f}".rstrip("0").rstrip(".")
    prefix = "from " if (lang == "en" and item.get("priceFrom")) else ("起" if item.get("priceFrom") else "")
    if lang == "en":
        en_period = "/mo promo" if period == "月(首期)" else PERIOD_EN.get(period, f"/{period}" if period else "")
        return f"{prefix}{sym}{p_str}{en_period}"
    return f"{prefix}{sym}{p_str}{f'/{period}' if period else ''}"


def fmt_price_compact(item: dict, lang: str = "zh") -> str:
    m = item.get("monthlyCny")
    if not isinstance(m, (int, float)):
        return "—"
    m_str = f"{float(m):.2f}".rstrip("0").rstrip(".")
    suffix = "/mo" if lang == "en" else "/月"
    currency = (item.get("currency") or "").upper()
    period = item.get("period") or ""
    term = item.get("term") or ""
    if not period and term:
        period = {
            "annual": "年",
            "monthly": "月",
            "quarterly": "季",
            "semiannual": "半年",
            "recurring": "月",
            "intro": "月(首期)",
        }.get(term, "")
    if currency in ("CNY", "RMB") and period == "月":
        return f"**¥{m_str}**{suffix}"
    orig = fmt_price(item, lang)
    if orig == "—":
        return f"**¥{m_str}**{suffix}"
    return f"**¥{m_str}**{suffix} ({orig})"


def provider_link(item: dict) -> str:
    pid = urllib.parse.quote(str(item.get("provider") or ""))
    raw_name = str(item.get("providerName") or item.get("brand") or item.get("provider") or "Unknown")
    short = re.sub(r"\s*\([^)]*\)$", "", raw_name).strip() or raw_name
    name = md_escape(truncate(short, 18))
    return f"[{name}]({BASE_URL}/provider/{pid})" if pid else name


def plan_href(item: dict) -> str:
    if item.get("planId") or (item.get("id") and not item.get("buyPath", "").startswith("/go/deal/")):
        pid = urllib.parse.quote(str(item.get("planId") or item.get("id") or ""), safe="")
        return f"{BASE_URL}/plan/{pid}"
    q = urllib.parse.quote(str(item.get("brand") or item.get("name") or ""), safe="")
    return f"{BASE_URL}/deals?q={q}" if q else f"{BASE_URL}/deals"


def provider_plan_cell(item: dict) -> str:
    plan_name = md_escape(truncate(str(item.get("name") or ""), 30))
    return f"{provider_link(item)} · [{plan_name}]({plan_href(item)})"


NICHE_IP_RE = re.compile(r"(?:ipv6|v6[\s_-]*only|纯\s*v6|仅\s*v6|v4nat|\bnat\b)", re.IGNORECASE)


def is_niche_ip(item: dict) -> bool:
    tags = set(item.get("ipTags") or [])
    if tags & {"仅 IPv6", "NAT", "共享 IP"}:
        return True
    name = str(item.get("name") or "")
    return bool(NICHE_IP_RE.search(name))


def prefer_standard_ipv4(items: list[dict], limit: int = 30) -> list[dict]:
    standard = [x for x in items if not is_niche_ip(x)]
    if len(standard) >= limit:
        return standard[:limit]
    niche = [x for x in items if is_niche_ip(x)]
    return (standard + niche)[:limit]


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
        niche = 1 if is_niche_ip(x) else 0
        m = float(x.get("monthlyCny") or 999999)
        price_tier = 0 if m <= 35 else (1 if m <= 80 else 2)
        top_val = 0 if x.get("isTopValue") else 1
        pct_bucket = -int((x.get("peerPercentile") or 0) // 10)
        rtt = x.get("bestRtt")
        good_rtt = 0 if (isinstance(rtt, (int, float)) and rtt <= 220) else 1
        ram = x.get("ram")
        ram_unit = (x.get("ramUnit") or "GB").upper()
        tiny_ram = 1 if (isinstance(ram, (int, float)) and ram_unit.startswith("G") and ram < 0.5) else 0
        return (niche, tiny_ram, price_tier, top_val, pct_bucket, good_rtt, m)

    ordered = sorted(dedup.values(), key=sort_key)

    selected: list[dict] = []
    seen_ids: set[str] = set()
    seen_specs: set[tuple] = set()
    counts: dict[str, int] = {}

    for max_per_provider, allow_niche in ((2, False), (3, False), (3, True)):
        for item in ordered:
            pid = item["id"]
            if pid in seen_ids:
                continue
            if not allow_niche and is_niche_ip(item):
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


def build_table(items: list[dict], lang: str = "zh", limit: int | None = None, start_rank: int = 1) -> str:
    rows = items[:limit] if limit else items
    if not rows:
        return "_暂无满足条件的有货套餐，请前往 [vps0.cc](https://vps0.cc/) 查看。_" if lang == "zh" else "_No matching in-stock plans right now. Check [vps0.cc](https://vps0.cc/)._"

    header = (
        "| # | Provider / Plan | Region | Specs | Network / IP | Monthly |\n"
        "| :---: | :--- | :--- | :--- | :--- | ---: |"
        if lang == "en"
        else "| # | 厂商 / 型号 | 地区 | 配置 | 线路 / IP | 折合月付 |\n"
        "| :---: | :--- | :--- | :--- | :--- | ---: |"
    )

    lines = [header]
    for idx, item in enumerate(rows, start_rank):
        lines.append(
            f"| {idx} | {provider_plan_cell(item)} | {md_escape(fmt_location(item, lang))} | "
            f"{md_escape(fmt_specs(item, lang))} | {md_escape(fmt_tags(item, lang))} | "
            f"{md_escape(fmt_price_compact(item, lang))} |"
        )
    return "\n".join(lines)


def build_movers_block(
    restocks: list[dict],
    drops: list[dict],
    deals: list[dict],
    lang: str = "zh",
    limit: int = 5,
    max_per_provider: int = 2,
) -> str:
    lines: list[str] = []
    prov_counts: dict[str, int] = {}

    def can_take(prov_key: str) -> bool:
        if prov_counts.get(prov_key, 0) >= max_per_provider:
            return False
        prov_counts[prov_key] = prov_counts.get(prov_key, 0) + 1
        return True

    if restocks or drops:
        for item in drops:
            if len(lines) >= limit:
                break
            prov = str(item.get("providerName") or item.get("provider") or "")
            if not can_take(prov):
                continue
            prev_m = item.get("_prevMonthlyCny")
            curr_m = item.get("monthlyCny")
            pct = item.get("_dropPct", 0)
            name = code_safe(item.get("name"), 38)
            pid = urllib.parse.quote(str(item.get("id") or ""), safe="")
            loc = md_escape(fmt_location(item, lang))
            if lang == "en":
                lines.append(f"- **Drop -{pct:.0f}%** · {md_escape(prov)} `{name}` ({loc}) — ¥{prev_m:.2f} -> **¥{curr_m:.2f}/mo** · [View]({BASE_URL}/plan/{pid})")
            else:
                lines.append(f"- **降价 -{pct:.0f}%** · {md_escape(prov)} `{name}`（{loc}）— ¥{prev_m:.2f} -> **¥{curr_m:.2f}/月** · [查看]({BASE_URL}/plan/{pid})")
        for item in restocks:
            if len(lines) >= limit:
                break
            prov = str(item.get("providerName") or item.get("provider") or "")
            if not can_take(prov):
                continue
            name = code_safe(item.get("name"), 38)
            pid = urllib.parse.quote(str(item.get("id") or ""), safe="")
            loc = md_escape(fmt_location(item, lang))
            curr_m = item.get("monthlyCny")
            if lang == "en":
                lines.append(f"- **Restock** · {md_escape(prov)} `{name}` ({loc}) — **¥{curr_m:.2f}/mo** · [View]({BASE_URL}/plan/{pid})")
            else:
                lines.append(f"- **新补货** · {md_escape(prov)} `{name}`（{loc}）— **¥{curr_m:.2f}/月** · [查看]({BASE_URL}/plan/{pid})")
    if not lines and deals:
        for d in deals:
            if len(lines) >= limit:
                break
            brand = str(d.get("brand") or d.get("provider") or "")
            if not can_take(brand):
                continue
            name = code_safe(d.get("name"), 38)
            m = d.get("monthlyCny")
            price_txt = f"¥{m:.2f}/{'mo' if lang == 'en' else '月'}" if isinstance(m, (int, float)) else fmt_price(d, lang)
            q = urllib.parse.quote(str(d.get("brand") or d.get("name") or ""), safe="")
            if lang == "en":
                lines.append(f"- **Deal** · {md_escape(brand)} `{name}` — **{price_txt}** ({fmt_price(d, 'en')}) · [Deal]({BASE_URL}/deals?q={q})")
            else:
                lines.append(f"- **特惠** · {md_escape(brand)} `{name}` — **{price_txt}**（{fmt_price(d, 'zh')}）· [查看]({BASE_URL}/deals?q={q})")
    if not lines:
        return "_本轮暂无明显补货或降价。_" if lang == "zh" else "_No restocks or price drops in this run._"
    return "\n".join(lines)


def render_zh_readme(
    summary: dict,
    updated_bj: str,
    top50: list[dict],
    cn_opt: list[dict],
    budget: list[dict],
    restocks: list[dict],
    drops: list[dict],
    deals: list[dict],
) -> str:
    providers = int(summary.get("providers", 491))
    plans = int(summary.get("plans", 15200))
    available = int(summary.get("available", len(top50)))

    return f"""<p align="center">
  <a href="https://vps0.cc/">
    <img src="./assets/logo.svg" alt="VPS0.cc" width="72" height="72" />
  </a>
</p>

<h1 align="center">Awesome VPS Stock</h1>

<p align="center">
  每 12 小时同步一次 <strong>{providers} 家厂商 / {plans:,} 款套餐</strong>的库存和月付折算价（当前有货 <strong>{available:,}</strong> 款，更新于 <code>{updated_bj}</code> UTC+8），另附 <code>curl vps0.cc/ip</code> 查 IP 和 GitHub Actions 补货提醒。
</p>

<p align="center">
  <a href="./README.md"><strong>English</strong></a> ·
  <a href="https://vps0.cc/">vps0.cc</a> ·
  <a href="https://vps0.cc/providers">厂商档案</a> ·
  <a href="https://vps0.cc/deals">捡漏区</a> ·
  <a href="https://vps0.cc/ipcheck">IP 纯净度</a> ·
  <a href="https://vps0.cc/reviews">线路测评</a> ·
  <a href="https://vps0.cc/guides">选购指南</a> ·
  <a href="./feed.xml">Atom RSS</a>
</p>

<p align="center">
  <a href="{REPO_URL}/actions/workflows/update-vps-stock.yml"><img src="{REPO_URL}/actions/workflows/update-vps-stock.yml/badge.svg" alt="Auto Update"></a>
  <img src="https://img.shields.io/badge/Providers-{providers}-1d4ed8?style=flat-square" alt="Providers">
  <img src="https://img.shields.io/badge/Plans-{plans}-0f766e?style=flat-square" alt="Plans">
  <img src="https://img.shields.io/badge/In%20Stock-{available}-15803d?style=flat-square" alt="In Stock">
  <img src="https://img.shields.io/badge/Updated-{urllib.parse.quote(updated_bj.replace('-', '--'))}-475569?style=flat-square" alt="Updated">
</p>

---

## 一行命令查 IP 纯净度

只用 `curl` 查出口 IP，不在本地执行脚本（Linux / macOS / Git Bash 可直接跑，Windows PowerShell 请用 `irm vps0.cc/ip`）：

```bash
curl vps0.cc/ip                  # 查本机出口 IP 纯净度
curl vps0.cc/ip/1.1.1.1          # 查任意 IP / 域名 / ASN（如 AS13335）
curl "vps0.cc/ip?md=1"           # 输出论坛 Markdown 表格（另支持 ?json=1 / ?plain=1）
```

习惯命令行参数也可以用 `bash <(curl -sL vps0.cc/ip.sh) [IP|域名|ASN] [--md|--json|--plain]`；需要 5 节点实时 Ping 看网页版 [vps0.cc/ipcheck](https://vps0.cc/ipcheck)。

```text
╭─ VPS0.cc · IP Purity Report ──────────────────────────────
│ IP         1.1.1.1 (IPv4)
│ Location   AU · Queensland · Brisbane
│ ASN / Org  AS13335 · Cloudflare, Inc.
│ Type       Native · Hosting
│ Risk       █░░░░░░░░░  12/100 · Low
│ Blocklist  ✓ Clean (0/2 checked)
│ AI Access  ✓ Claude   ✓ OpenAI   ✓ Gemini
│ Report     https://vps0.cc/ipcheck?ip=1.1.1.1
╰────────────────────────────────────────────────────────────
```

---

## 免费自建补货盯盘（Fork 即用）

Fork 本仓库后，取消 [`.github/workflows/watch-my-vps.yml`](./.github/workflows/watch-my-vps.yml) 里 `schedule` 的注释，就能借 GitHub Actions 每小时查一次库存，不用自己挂服务器：

- 筛选条件（Repository Variables）：`WATCH_REGION`（如 `JP`）、`WATCH_MAX_CNY`（如 `35`）、`WATCH_ROUTE`（如 `CN2 GIA`）、`WATCH_QUERY`
- 通知渠道（Repository Secrets）：`WEBHOOK_URL`（飞书 / 钉钉 / Discord / Bark / Server酱）或 `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID`
- 原始数据：[`data/snapshot.json`](./data/snapshot.json)（每 12 小时更新）和 [`feed.xml`](./feed.xml)（Atom RSS）

---

## 专题榜单

| 专题 | 仓库文档 | 主站实时筛选 |
| :--- | :--- | :--- |
| 三网优化（CN2 GIA / 9929 / CMIN2 / HiNet） | [Top 30](./docs/cn-optimized.md) | [CN2 GIA](https://vps0.cc/vps/cn2-gia) · [9929](https://vps0.cc/vps/as9929) · [CMIN2](https://vps0.cc/vps/cmin2) |
| 原生 / 家宽住宅 IP | [Top 30](./docs/native-ip.md) | [原生 IP 专题](https://vps0.cc/vps/native-ip) |
| 低价入门（月均 ≤ ¥35） | [Top 30](./docs/budget-vps.md) | [捡漏区](https://vps0.cc/deals) |
| 热门地区（日 / 港 / 美 / 新） | [地区精选](./docs/regions.md) | [日本](https://vps0.cc/vps/jp) · [香港](https://vps0.cc/vps/hk) · [美国](https://vps0.cc/vps/us) · [新加坡](https://vps0.cc/vps/sg) |

<details>
<summary>速览：三网优化 Top 10</summary>

{build_table(cn_opt, "zh", limit=10)}

</details>

<details>
<summary>速览：月均 ≤ ¥35 Top 10</summary>

{build_table(budget, "zh", limit=10)}

</details>

---

## 有货性价比榜（月付 ≤ ¥120）

只列当前有货的独立 IPv4 常规配置，每家厂商最多取 2 款。高配独服或 IPv6/NAT 机型去 [vps0.cc](https://vps0.cc/) 按条件筛。

{build_table(top50[:10], "zh", start_rank=1)}

<details>
<summary>展开查看 #11 – #50（共 50 款 · <a href="./docs/top50.md">独立完整页</a>）</summary>

{build_table(top50[10:50], "zh", start_rank=11)}

</details>

---

## 近期补货 / 降价

> 完整记录：[docs/daily-movers.md](./docs/daily-movers.md) · RSS：`{FEED_URL}`

{build_movers_block(restocks, drops, deals, "zh", limit=5, max_per_provider=2)}

---

## 厂商接入与社区

- 厂商或用户想补充公开定价页 / JSON 接口，可直接提 [Submit Provider]({REPO_URL}/issues/new?template=submit-provider.yml)（TovaHub、Zenyx、Adapt Cloud、FREAKHOSTING 都是通过 Issue 接入的）。
- 反馈线路或 IP 实测：[Benchmark Report]({REPO_URL}/issues/new?template=benchmark-report.yml) · [Discussions]({REPO_URL}/discussions) · [Telegram 群](https://t.me/+EPmM0bqTmSJkNDk1)

数据来自 [vps0.cc](https://vps0.cc/)，价格和库存变动较快，下单前请以厂商结账页为准。
"""


def render_en_readme(
    summary: dict,
    updated_utc: str,
    top50: list[dict],
    native_ip: list[dict],
    restocks: list[dict],
    drops: list[dict],
    deals: list[dict],
) -> str:
    providers = int(summary.get("providers", 491))
    plans = int(summary.get("plans", 15200))
    available = int(summary.get("available", len(top50)))

    return f"""<p align="center">
  <a href="https://vps0.cc/">
    <img src="./assets/logo.svg" alt="VPS0.cc" width="72" height="72" />
  </a>
</p>

<h1 align="center">Awesome VPS Stock</h1>

<p align="center">
  Tracks in-stock VPS plans across <strong>{providers} providers / {plans:,} plans</strong> (<strong>{available:,}</strong> in stock as of <code>{updated_utc}</code> UTC), refreshed twice a day. Also includes a <code>curl vps0.cc/ip</code> check and a GitHub Actions restock watcher.
</p>

<p align="center">
  <a href="./README_ZH.md"><strong>简体中文</strong></a> ·
  <a href="https://vps0.cc/">vps0.cc</a> ·
  <a href="https://vps0.cc/providers">Providers</a> ·
  <a href="https://vps0.cc/deals">Deals</a> ·
  <a href="https://vps0.cc/ipcheck">IP Check</a> ·
  <a href="https://vps0.cc/reviews">Reviews</a> ·
  <a href="https://vps0.cc/guides">Guides</a> ·
  <a href="./feed.xml">Atom RSS</a>
</p>

<p align="center">
  <a href="{REPO_URL}/actions/workflows/update-vps-stock.yml"><img src="{REPO_URL}/actions/workflows/update-vps-stock.yml/badge.svg" alt="Auto Update"></a>
  <img src="https://img.shields.io/badge/Providers-{providers}-1d4ed8?style=flat-square" alt="Providers">
  <img src="https://img.shields.io/badge/Plans-{plans}-0f766e?style=flat-square" alt="Plans">
  <img src="https://img.shields.io/badge/In%20Stock-{available}-15803d?style=flat-square" alt="In Stock">
  <img src="https://img.shields.io/badge/Updated-{urllib.parse.quote(updated_utc.replace('-', '--'))}-475569?style=flat-square" alt="Updated">
</p>

---

## One-Line IP Purity Check

Check an IP over plain `curl` without running any local script (on Windows PowerShell, use `irm vps0.cc/ip`):

```bash
curl vps0.cc/ip                  # check your current exit IP
curl vps0.cc/ip/1.1.1.1          # check any IP, domain, or ASN (e.g. AS13335)
curl "vps0.cc/ip?md=1"           # forum-ready Markdown table (or ?json=1 / ?plain=1)
```

Prefer CLI flags? Use `bash <(curl -sL vps0.cc/ip.sh) [ip|domain|asn] [--md|--json|--plain]`. For 5-region live ping, see [vps0.cc/ipcheck](https://vps0.cc/ipcheck).

```text
╭─ VPS0.cc · IP Purity Report ──────────────────────────────
│ IP         1.1.1.1 (IPv4)
│ Location   AU · Queensland · Brisbane
│ ASN / Org  AS13335 · Cloudflare, Inc.
│ Type       Native · Hosting
│ Risk       █░░░░░░░░░  12/100 · Low
│ Blocklist  ✓ Clean (0/2 checked)
│ AI Access  ✓ Claude   ✓ OpenAI   ✓ Gemini
│ Report     https://vps0.cc/ipcheck?ip=1.1.1.1
╰────────────────────────────────────────────────────────────
```

---

## Free Stock Watcher (Fork & Run)

Fork this repo and uncomment `schedule` in [`.github/workflows/watch-my-vps.yml`](./.github/workflows/watch-my-vps.yml) to check `vps0.cc` hourly on GitHub Actions without running your own server:

- Repository Variables: `WATCH_REGION` (e.g. `JP`), `WATCH_MAX_CNY` (e.g. `35`), `WATCH_ROUTE` (e.g. `CN2 GIA`), `WATCH_QUERY`
- Repository Secrets: `WEBHOOK_URL` (Discord / Feishu / DingTalk / Bark / generic) or `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID`
- Raw feeds: [`data/snapshot.json`](./data/snapshot.json) (updated every 12h) and [`feed.xml`](./feed.xml) (Atom RSS)

---

## Curated Lists

| Category | Repo List | Live Filter |
| :--- | :--- | :--- |
| China-Optimized (CN2 GIA / 9929 / CMIN2) | [Top 30](./docs/cn-optimized.md) | [CN2 GIA](https://vps0.cc/vps/cn2-gia) · [9929](https://vps0.cc/vps/as9929) |
| Native / Residential IP | [Top 30](./docs/native-ip.md) | [Native IP](https://vps0.cc/vps/native-ip) |
| Budget Picks (<= ¥35 / ~$5/mo) | [Top 30](./docs/budget-vps.md) | [Deals](https://vps0.cc/deals) |
| Regions (JP / HK / US / SG) | [Regional Picks](./docs/regions.md) | [JP](https://vps0.cc/vps/jp) · [HK](https://vps0.cc/vps/hk) · [US](https://vps0.cc/vps/us) · [SG](https://vps0.cc/vps/sg) |

<details>
<summary>Preview: Native / Residential IP Top 10</summary>

{build_table(native_ip, "en", limit=10)}

</details>

---

## Top 50 Best-Value In-Stock Plans (<= ¥120/mo)

Standard IPv4 plans only, capped at 2 plans per provider. Full live catalog & provider reviews at [vps0.cc](https://vps0.cc/).

{build_table(top50[:10], "en", start_rank=1)}

<details>
<summary>Show #11 – #50 (50 plans total · <a href="./docs/top50.md">Full Page</a>)</summary>

{build_table(top50[10:50], "en", start_rank=11)}

</details>

---

## Recent Movers

> Full log: [docs/daily-movers.md](./docs/daily-movers.md) · RSS: `{FEED_URL}`

{build_movers_block(restocks, drops, deals, "en", limit=5, max_per_provider=2)}

---

## Providers & Community

- Providers or users can submit public pricing pages or JSON feeds via [Submit Provider]({REPO_URL}/issues/new?template=submit-provider.yml) (TovaHub, Zenyx, Adapt Cloud, and FREAKHOSTING were added this way).
- Share network or IP tests: [Benchmark Report]({REPO_URL}/issues/new?template=benchmark-report.yml) · [Discussions]({REPO_URL}/discussions) · [Telegram](https://t.me/+EPmM0bqTmSJkNDk1)

Synced from [vps0.cc](https://vps0.cc/). Prices and stock change quickly, so double-check the provider checkout page before ordering.
"""


def render_subpage(title: str, subtitle: str, live_links: str, items: list[dict], updated_bj: str) -> str:
    return f"""# {title}

[中文总榜](../README_ZH.md) · [English](../README.md) · [vps0.cc](https://vps0.cc/) · {live_links}

> 更新：`{updated_bj}`（UTC+8）｜ 收录 `{len(items)}` 款

{subtitle}

{build_table(items, "zh")}
"""


def render_movers_page(restocks: list[dict], drops: list[dict], deals: list[dict], updated_bj: str) -> str:
    parts = [
        "# 今日库存与价格异动",
        "",
        "[中文总榜](../README_ZH.md) · [English](../README.md) · [捡漏区](https://vps0.cc/deals) · [Atom RSS](../feed.xml)",
        "",
        f"> 更新：`{updated_bj}`（UTC+8）",
        "",
        "## 新补货 & 降价机型",
        "",
        build_movers_block(restocks, drops, [], "zh", limit=15, max_per_provider=4)
        if (restocks or drops)
        else "_本次对比上一轮快照暂无新增补货或 ≥5% 降价机型。_",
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
        ("JP", "日本 Japan", "https://vps0.cc/vps/jp"),
        ("HK", "香港 Hong Kong", "https://vps0.cc/vps/hk"),
        ("US", "美国 United States", "https://vps0.cc/vps/us"),
        ("SG", "新加坡 Singapore", "https://vps0.cc/vps/sg"),
    ]
    for code, heading, url in meta:
        items = regions_map.get(code, [])
        sections.append(f"## {heading}\n\n实时筛选：[{url}]({url})\n\n{build_table(items, 'zh', limit=15)}\n")
    body = "\n".join(sections)
    return f"""# 热门地区有货 VPS 精选（JP / HK / US / SG）

[中文总榜](../README_ZH.md) · [English](../README.md) · [vps0.cc](https://vps0.cc/) · [捡漏区](https://vps0.cc/deals)

> 更新：`{updated_bj}`（UTC+8）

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
            if prev_idx:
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
        data = fetch_json(url, required=False)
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
    native_data = fetch_json(f"{BASE_URL}/api/stock?status=in&preset=native-ip&sort=monthly&page=1&pageSize=50", required=False)
    native_ip = prefer_standard_ipv4((native_data or {}).get("items") or prev.get("nativeIp") or [], limit=30)

    time.sleep(REQUEST_GAP_SECONDS)
    budget_data = fetch_json(f"{BASE_URL}/api/stock?status=in&budget=35&sort=default&page=1&pageSize=50", required=False)
    budget = prefer_standard_ipv4((budget_data or {}).get("items") or prev.get("budget") or [], limit=30)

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
        render_en_readme(summary, updated_utc, top50, native_ip, restocks, drops, deals),
        encoding="utf-8",
    )
    (ROOT / "README_ZH.md").write_text(
        render_zh_readme(summary, updated_bj, top50, cn_opt, budget, restocks, drops, deals),
        encoding="utf-8",
    )
    (DOCS_DIR / "top50.md").write_text(
        render_subpage(
            "Top 50 性价比有货榜（月付 ≤ ¥120）",
            "仅保留 `in-stock` 且等效月付 `≤ ¥120` 的常规配置，每家厂商最多展示 2 款。完整实时筛选请前往 [vps0.cc](https://vps0.cc/)。",
            "[捡漏区](https://vps0.cc/deals) · [IP 纯净度](https://vps0.cc/ipcheck)",
            top50,
            updated_bj,
        ),
        encoding="utf-8",
    )
    (DOCS_DIR / "daily-movers.md").write_text(
        render_movers_page(restocks, drops, deals, updated_bj),
        encoding="utf-8",
    )
    (DOCS_DIR / "cn-optimized.md").write_text(
        render_subpage(
            "三网优化线路有货 VPS Top 30（CN2 GIA / AS9929 / CMIN2 / HiNet）",
            "中国大陆方向直连或回程优化且当前有货的套餐，含实测延迟。",
            "[CN2 GIA](https://vps0.cc/vps/cn2-gia) · [AS9929](https://vps0.cc/vps/as9929) · [CMIN2](https://vps0.cc/vps/cmin2) · [台湾 HiNet](https://vps0.cc/vps/tw-hinet)",
            cn_opt[:30],
            updated_bj,
        ),
        encoding="utf-8",
    )
    (DOCS_DIR / "native-ip.md").write_text(
        render_subpage(
            "原生 IP / 住宅家宽有货 VPS Top 30",
            "自带原生 IP、双 ISP 或住宅家宽标签的在售套餐，下单后可用 [vps0.cc/ipcheck](https://vps0.cc/ipcheck) 复测纯净度。",
            "[原生/家宽专题](https://vps0.cc/vps/native-ip) · [IP 纯净度查询](https://vps0.cc/ipcheck)",
            native_ip[:30],
            updated_bj,
        ),
        encoding="utf-8",
    )
    (DOCS_DIR / "budget-vps.md").write_text(
        render_subpage(
            "低价入门有货 VPS Top 30（折合月付 ≤ ¥35）",
            "全周期折算等效月付不超过 ¥35 的有货套餐。",
            "[捡漏区](https://vps0.cc/deals)",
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
