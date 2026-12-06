#!/usr/bin/env python3
"""Fetch live in-stock VPS rankings from VPS0.cc and update Markdown & JSON files."""

from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
DATA_DIR = ROOT / "data"
SNAPSHOT_PATH = DATA_DIR / "snapshot.json"

BASE_URL = "https://vps0.cc"
USER_AGENT = "awesome-vps-stock-bot/1.0 (+https://github.com/e-laniakea/awesome-vps-stock)"
BACKOFF_SECONDS = [3, 6, 10, 15, 22]
REQUEST_GAP_SECONDS = 2.0

FLAGS = {
    "JP": "🇯🇵",
    "HK": "🇭🇰",
    "TW": "🇹🇼",
    "SG": "🇸🇬",
    "US": "🇺🇸",
    "DE": "🇩🇪",
    "GB": "🇬🇧",
    "UK": "🇬🇧",
    "KR": "🇰🇷",
    "NL": "🇳🇱",
    "FR": "🇫🇷",
    "CA": "🇨🇦",
    "AU": "🇦🇺",
    "FI": "🇫🇮",
    "SE": "🇸🇪",
    "NO": "🇳🇴",
    "CH": "🇨🇭",
    "AT": "🇦🇹",
    "PL": "🇵🇱",
    "IT": "🇮🇹",
    "ES": "🇪🇸",
    "TR": "🇹🇷",
    "IN": "🇮🇳",
    "MY": "🇲🇾",
    "TH": "🇹🇭",
    "VN": "🇻🇳",
    "ID": "🇮🇩",
    "PH": "🇵🇭",
    "BR": "🇧🇷",
    "RU": "🇷🇺",
    "AE": "🇦🇪",
    "ZA": "🇿🇦",
}

COUNTRY_ZH = {
    "JP": "日本",
    "HK": "香港",
    "TW": "台湾",
    "SG": "新加坡",
    "US": "美国",
    "DE": "德国",
    "GB": "英国",
    "KR": "韩国",
    "NL": "荷兰",
    "FR": "法国",
    "CA": "加拿大",
    "AU": "澳大利亚",
    "FI": "芬兰",
    "SE": "瑞典",
    "CH": "瑞士",
    "AT": "奥地利",
    "PL": "波兰",
    "IT": "意大利",
    "ES": "西班牙",
    "TR": "土耳其",
    "IN": "印度",
    "MY": "马来西亚",
    "TH": "泰国",
    "VN": "越南",
    "ID": "印度尼西亚",
    "PH": "菲律宾",
    "BR": "巴西",
    "RU": "俄罗斯",
    "AE": "阿联酋",
    "ZA": "南非",
}

COUNTRY_EN = {
    "JP": "Japan",
    "HK": "Hong Kong",
    "TW": "Taiwan",
    "SG": "Singapore",
    "US": "United States",
    "DE": "Germany",
    "GB": "United Kingdom",
    "KR": "South Korea",
    "NL": "Netherlands",
    "FR": "France",
    "CA": "Canada",
    "AU": "Australia",
    "FI": "Finland",
    "SE": "Sweden",
    "CH": "Switzerland",
    "AT": "Austria",
    "PL": "Poland",
    "IT": "Italy",
    "ES": "Spain",
    "TR": "Turkey",
    "IN": "India",
    "MY": "Malaysia",
    "TH": "Thailand",
    "VN": "Vietnam",
    "ID": "Indonesia",
    "PH": "Philippines",
    "BR": "Brazil",
    "RU": "Russia",
    "AE": "UAE",
    "ZA": "South Africa",
}

CURRENCY_SYM = {
    "USD": "$",
    "EUR": "€",
    "GBP": "£",
    "CNY": "¥",
    "RMB": "¥",
    "JPY": "JP¥",
    "HKD": "HK$",
    "TWD": "NT$",
    "SGD": "S$",
    "CAD": "CA$",
    "AUD": "A$",
    "KRW": "₩",
    "RUB": "₽",
    "ZAR": "R",
    "INR": "₹",
}

PERIOD_EN = {
    "月": "/mo",
    "季": "/qtr",
    "半年": "/6mo",
    "年": "/yr",
    "两年": "/2yr",
    "三年": "/3yr",
    "五年": "/5yr",
    "小时": "/hr",
    "天": "/day",
    "一次性": " once",
}

IP_TAG_EN = {
    "原生 IP": "Native IP",
    "家宽": "Residential",
    "双 ISP": "Dual-ISP",
    "广播 IP": "Broadcast IP",
    "仅 IPv6": "IPv6-Only",
    "独享 IP": "Dedicated IP",
    "独享固定 IP": "Dedicated Static IP",
    "固定 IP": "Static IP",
    "动态 IP": "Dynamic IP",
    "共享 IP": "Shared IP",
    "大陆优化": "CN Optimized",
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
    s = " ".join(s.split())
    return s.replace("|", "\\|")


def fetch_json(url: str, required: bool = True) -> dict | None:
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json",
    }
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
        unit = item.get("ramUnit") or "GB"
        parts.append(f"{fmt_num(item['ram'])}{unit}")
    if item.get("disk") is not None:
        unit = item.get("diskUnit") or "GB"
        parts.append(f"{fmt_num(item['disk'])}{unit}")
    base = " / ".join(parts) if parts else "—"
    net = item.get("traffic") or item.get("bandwidth")
    if net:
        if lang == "en":
            net = fmt_net_en(str(net))
        return f"{base} · {net}"
    return base


def fmt_location(item: dict, lang: str = "zh") -> str:
    code = (item.get("country") or "").upper()
    flag = FLAGS.get(code, "🌐")
    if lang == "en":
        country = COUNTRY_EN.get(code, code or "Global")
        return f"{flag} {country}"
    country = COUNTRY_ZH.get(code, code or "全球")
    city = item.get("city") or ""
    if city and city != country:
        return f"{flag} {country}·{city}"
    return f"{flag} {country}"


def fmt_tags(item: dict, lang: str = "zh") -> str:
    routes = [r for r in (item.get("routes") or []) if r]
    raw_ips = [t for t in (item.get("ipTags") or []) if t and t not in ("IPv4", "IPv6")]
    if lang == "en":
        ips = [IP_TAG_EN.get(t, t) for t in raw_ips]
    else:
        ips = raw_ips
    combined = []
    for tag in routes + ips:
        if tag not in combined:
            combined.append(tag)
    if not combined:
        if "仅 IPv6" in (item.get("ipTags") or []):
            return "IPv6-Only"
        return "BGP / Standard" if lang == "en" else "常规线路"
    return ", ".join(combined[:3])


def fmt_price(item: dict, lang: str = "zh") -> str:
    price = item.get("price")
    currency = (item.get("currency") or "").upper()
    period = item.get("period") or ""
    if price is None:
        return "—"
    sym = CURRENCY_SYM.get(currency, f"{currency} " if currency else "")
    p_str = f"{price:.2f}".rstrip("0").rstrip(".")
    prefix = "from " if (lang == "en" and item.get("priceFrom")) else ("起 " if item.get("priceFrom") else "")
    if lang == "en":
        per = PERIOD_EN.get(period, f"/{period}" if period else "")
        return f"{prefix}{sym}{p_str}{per}"
    per = f"/{period}" if period else ""
    return f"{prefix}{sym}{p_str}{per}"


def fmt_monthly(item: dict, lang: str = "zh") -> str:
    m = item.get("monthlyCny")
    if not isinstance(m, (int, float)):
        return "—"
    suffix = "/mo" if lang == "en" else "/月"
    return f"**¥{m:.2f}**{suffix}"


def provider_link(item: dict) -> str:
    pid = urllib.parse.quote(str(item.get("provider") or ""))
    name = md_escape(item.get("providerName") or item.get("provider") or "Unknown")
    return f"[{name}]({BASE_URL}/providers/{pid})"


def plan_link(item: dict, lang: str = "zh") -> str:
    pid = urllib.parse.quote(str(item.get("id") or ""), safe="")
    label = "Live Stock" if lang == "en" else "查看实时库存"
    return f"[{label}]({BASE_URL}/#overview?plan={pid})"


def select_top50(candidates: list[dict]) -> list[dict]:
    dedup: dict[str, dict] = {}
    for item in candidates:
        pid = item.get("id")
        if not pid:
            continue
        if item.get("filterStatus") != "in":
            continue
        if not isinstance(item.get("monthlyCny"), (int, float)):
            continue
        dedup[pid] = item

    def sort_key(x: dict) -> tuple:
        ipv6_only = 1 if "仅 IPv6" in (x.get("ipTags") or []) else 0
        top_val = 0 if x.get("isTopValue") else 1
        pct = -(x.get("peerPercentile") or 0)
        has_rtt = 0 if isinstance(x.get("bestRtt"), (int, float)) else 1
        monthly = x.get("monthlyCny") or 999999
        return (ipv6_only, top_val, pct, has_rtt, monthly)

    ordered = sorted(dedup.values(), key=sort_key)

    selected: list[dict] = []
    seen_ids: set[str] = set()
    counts: dict[str, int] = {}

    # Pass 1: IPv4-capable plans, max 2 per provider
    for item in ordered:
        if "仅 IPv6" in (item.get("ipTags") or []):
            continue
        prov = item.get("provider") or ""
        if counts.get(prov, 0) >= 2:
            continue
        selected.append(item)
        seen_ids.add(item["id"])
        counts[prov] = counts.get(prov, 0) + 1
        if len(selected) >= 50:
            return selected

    # Pass 2: IPv4-capable plans, relax to max 3 per provider
    for item in ordered:
        if item["id"] in seen_ids or "仅 IPv6" in (item.get("ipTags") or []):
            continue
        prov = item.get("provider") or ""
        if counts.get(prov, 0) >= 3:
            continue
        selected.append(item)
        seen_ids.add(item["id"])
        counts[prov] = counts.get(prov, 0) + 1
        if len(selected) >= 50:
            return selected

    # Pass 3: fill any remaining slots up to 50
    for item in ordered:
        if item["id"] in seen_ids:
            continue
        selected.append(item)
        seen_ids.add(item["id"])
        if len(selected) >= 50:
            break
    return selected


def build_table(items: list[dict], lang: str = "zh", limit: int | None = None) -> str:
    rows = items[:limit] if limit else items
    if not rows:
        return "_暂无满足条件的有货套餐，请前往 [VPS0.cc](https://vps0.cc/) 查看实时状态。_" if lang == "zh" else "_No matching in-stock plans right now. Check [VPS0.cc](https://vps0.cc/) for live updates._"

    if lang == "en":
        header = (
            "| # | Provider | Plan | Location | Specs | Network / IP | Price | Equiv. Monthly | Action |\n"
            "| :---: | :--- | :--- | :--- | :--- | :--- | :--- | ---: | :---: |"
        )
    else:
        header = (
            "| # | 厂商 | 型号 | 地区 | 配置 | 线路 / IP | 原价 | 折合月付 | 实时核验 |\n"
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


def render_zh_readme(
    summary: dict,
    updated_bj: str,
    top50: list[dict],
    cn_opt: list[dict],
    native_ip: list[dict],
    budget: list[dict],
) -> str:
    providers = summary.get("providers", 116)
    plans = summary.get("plans", 8100)
    available = summary.get("available", len(top50))

    return f"""# Awesome VPS Stock · 全球高性价比有货 VPS 实时榜单（每日自动更新）

[🇺🇸 English Version](./README_EN.md) · [🌐 实时库存看板](https://vps0.cc/) · [🔥 捡漏区](https://vps0.cc/deals) · [🛡️ IP 纯净度检测](https://vps0.cc/ipcheck) · [📈 线路测评](https://vps0.cc/reviews) · [📖 技术教程](https://vps0.cc/guides)

[![Auto Update](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml/badge.svg)](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml)
![Providers](https://img.shields.io/badge/Providers-{providers}%2B-1d4ed8?style=flat-square)
![Total Plans](https://img.shields.io/badge/Tracked%20Plans-{plans}%2B-0f766e?style=flat-square)
![In Stock](https://img.shields.io/badge/In%20Stock-{available}-15803d?style=flat-square)
![Updated](https://img.shields.io/badge/Updated-{urllib.parse.quote(updated_bj.replace('-', '--'))}-475569?style=flat-square)

> 由 **[VPS0.cc](https://vps0.cc/)** 实时监控引擎驱动，通过 GitHub Actions 每天自动拉取全球 **{providers} 家 VPS 厂商、{plans}+ 官方套餐** 最新库存与汇率，统一折算为**等效人民币月付**（年付÷12、小时×730）生成本榜单。
>
> **最后更新**：`{updated_bj}`（北京时间 UTC+8）｜ **当前全站有货**：`{available}` 款

---

## ✨ 为什么用这个仓库（& VPS0.cc）？

- **不看缺货空气鸡**：只收录当前实时核验**有货（In Stock）**的官方套餐，避免点进去全是 Out of Stock。
- **全周期统一比价**：把 USD / EUR / GBP / JPY / HKD 与年付 / 季付 / 月付 / 小时付统一折算为等效人民币月付，一眼看穿真实性价比。
- **内置 IP 纯净度 & 线路探针**：买前先去 [VPS0.cc/ipcheck](https://vps0.cc/ipcheck) 查 0–100 风险分、原生/广播识别、Claude/OpenAI 地区支持与多点延迟。
- **零门槛开源数据**：同步提供结构化 [`data/snapshot.json`](./data/snapshot.json) 快照与命令行一键 IP 检测脚本。

---

## 🏆 今日 Top 50 性价比有货 VPS 榜单

> 按同区同配置性价比（`isTopValue` / 同档分位数 / 实测延迟 / 等效月付）综合排序，每家厂商最多展示 2 款代表机型以保证多样性。完整 **{available}** 款有货筛选请前往 **[VPS0.cc 实时看板](https://vps0.cc/)**。

{build_table(top50, "zh")}

---

## 🎯 高频场景精选（分类子榜）

### 1. 🚄 三网优化线路有货 Top 10（CN2 GIA / AS9929 / CMIN2 / HiNet）

> 查看完整 30 款榜单：[docs/cn-optimized.md](./docs/cn-optimized.md) ｜ 线上实时专题：[CN2 GIA](https://vps0.cc/vps/cn2-gia) · [AS9929](https://vps0.cc/vps/as9929) · [CMIN2](https://vps0.cc/vps/cmin2) · [台湾 HiNet](https://vps0.cc/vps/tw-hinet)

{build_table(cn_opt, "zh", limit=10)}

### 2. 🏠 原生 / 住宅家宽 IP 有货 Top 10（AI / 跨境 / 流媒体友好）

> 查看完整 30 款榜单：[docs/native-ip.md](./docs/native-ip.md) ｜ 线上专题：[原生/家宽专题](https://vps0.cc/vps/native-ip) ｜ 免费体检：[IP 纯净度查询](https://vps0.cc/ipcheck)

{build_table(native_ip, "zh", limit=10)}

### 3. 💰 月均 ≤ ¥35 捡漏性价比 Top 10

> 查看完整 30 款榜单：[docs/budget-vps.md](./docs/budget-vps.md) ｜ 线上捡漏区：[VPS0.cc/deals](https://vps0.cc/deals)

{build_table(budget, "zh", limit=10)}

---

## 🌏 按热门地区直达（实时库存专题）

> 查看各地区有货精选列表：[docs/regions.md](./docs/regions.md)

| 地区 | 线上实时库存专题 | 地区 | 线上实时库存专题 |
| :--- | :--- | :--- | :--- |
| 🇯🇵 日本 Japan | [vps0.cc/vps/jp](https://vps0.cc/vps/jp) | 🇺🇸 美国 United States | [vps0.cc/vps/us](https://vps0.cc/vps/us) |
| 🇭🇰 香港 Hong Kong | [vps0.cc/vps/hk](https://vps0.cc/vps/hk) | 🇩🇪 德国 Germany | [vps0.cc/vps/de](https://vps0.cc/vps/de) |
| 🇹🇼 台湾 Taiwan | [vps0.cc/vps/tw](https://vps0.cc/vps/tw) | 🇬🇧 英国 UK | [vps0.cc/vps/gb](https://vps0.cc/vps/gb) |
| 🇸🇬 新加坡 Singapore | [vps0.cc/vps/sg](https://vps0.cc/vps/sg) | 🇰🇷 韩国 South Korea | [vps0.cc/vps/kr](https://vps0.cc/vps/kr) |

---

## 🛠️ 命令行一键查 IP 纯净度（免安装依赖）

仓库自带 [`scripts/vps0-ip-check.sh`](./scripts/vps0-ip-check.sh)，可直接调用 `VPS0.cc` 公开 API 在终端查询任意 IP / 域名 / ASN 的纯净度风险分、原生/广播属性、黑名单与 AI 地区支持：

```bash
# 查询当前本机出口 IP
bash scripts/vps0-ip-check.sh

# 查询指定 IP、域名或 ASN
bash scripts/vps0-ip-check.sh 1.1.1.1
bash scripts/vps0-ip-check.sh AS13335
```

网页版支持生成 **2x 高清报告截图卡 + 全球 5 节点实时 Ping**：👉 **[https://vps0.cc/ipcheck](https://vps0.cc/ipcheck)**

---

## 📬 提交遗漏厂商 & 加入补货交流群

- **发现遗漏的高性价比 VPS 厂商或优惠页面？** 欢迎提交 [New Provider Issue](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=submit-provider.yml)！
- **订阅实时补货 / 交流讨论**：加入 [Telegram 交流群](https://t.me/+EPmM0bqTmSJkNDk1)，或直接在 [VPS0.cc](https://vps0.cc/) 为任意筛选组合开启浏览器 / Telegram 补货提醒。
- 如果本仓库帮到了你，欢迎点右上角 **Star ⭐** 支持持续更新！

---

> **免责声明**：本仓库所有数据均自动同步自 [VPS0.cc](https://vps0.cc/) 对各厂商官方公开订购页的核验结果，仅作选型参考与技术研究，实际价格、库存及服务条款以厂商官网结账页为准。
"""


def render_en_readme(
    summary: dict,
    updated_utc: str,
    top50: list[dict],
    cn_opt: list[dict],
    native_ip: list[dict],
    budget: list[dict],
) -> str:
    providers = summary.get("providers", 116)
    plans = summary.get("plans", 8100)
    available = summary.get("available", len(top50))

    return f"""# Awesome VPS Stock — Daily Top 50 In-Stock VPS Rankings

[🇨🇳 中文版](./README.md) · [🌐 Live Dashboard](https://vps0.cc/) · [🔥 Best Deals](https://vps0.cc/deals) · [🛡️ IP Purity Check](https://vps0.cc/ipcheck) · [📈 Route Reviews](https://vps0.cc/reviews) · [📖 Guides](https://vps0.cc/guides)

[![Auto Update](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml/badge.svg)](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml)
![Providers](https://img.shields.io/badge/Providers-{providers}%2B-1d4ed8?style=flat-square)
![Total Plans](https://img.shields.io/badge/Tracked%20Plans-{plans}%2B-0f766e?style=flat-square)
![In Stock](https://img.shields.io/badge/In%20Stock-{available}-15803d?style=flat-square)
![Updated](https://img.shields.io/badge/Updated-{urllib.parse.quote(updated_utc.replace('-', '--'))}-475569?style=flat-square)

> Automated twice-daily index of the **Top 50 best-value in-stock VPS plans** across **{providers}+ cloud & hosting providers ({plans}+ plans)**, powered by **[VPS0.cc](https://vps0.cc/)**. All currencies & billing cycles (hourly, monthly, quarterly, annual) are normalized to an equivalent monthly cost for fair side-by-side comparison.
>
> **Last Updated**: `{updated_utc}` (UTC) | **Currently In Stock**: `{available}` plans

---

## ✨ Highlights

- **Verified In-Stock Only**: Every plan listed below is verified `in-stock` against official checkout pages.
- **True Monthly Normalization**: Compare `$19.9/yr`, `€3.5/mo`, and hourly billing on a single scale.
- **Built-in IP / ASN Purity Checker**: Check 0–100 risk score, native vs. broadcast status, BGP prefixes, blocklists (Spamhaus / Blocklist.de / Feodo / DNSBL), and Globalping latency at **[vps0.cc/ipcheck](https://vps0.cc/ipcheck)**.
- **Open Machine-Readable Feed**: Grab the latest structured dataset directly from [`data/snapshot.json`](./data/snapshot.json).

---

## 🏆 Top 50 Best-Value In-Stock VPS Plans

> Ranked by peer value percentile, tested latency, and normalized monthly price (capped at 2 plans per provider for diversity). Explore all **{available}** in-stock plans at **[VPS0.cc](https://vps0.cc/)**.

{build_table(top50, "en")}

---

## 🎯 Curated Categories

- **🇨🇳 China-Optimized Routes (CN2 GIA / AS9929 / CMIN2 / HiNet)**: [Full List (Top 30)](./docs/cn-optimized.md) · [Live Page](https://vps0.cc/vps/cn2-gia)
- **🏠 Native / Residential IP VPS**: [Full List (Top 30)](./docs/native-ip.md) · [Live Page](https://vps0.cc/vps/native-ip)
- **💰 Budget Picks (≤ ¥35 / ~$5/mo)**: [Full List (Top 30)](./docs/budget-vps.md) · [Live Deals](https://vps0.cc/deals)
- **🌏 Regional Picks (JP / HK / US / SG)**: [Full List](./docs/regions.md)

### Quick Preview — Native / Residential IP Top 10

{build_table(native_ip, "en", limit=10)}

---

## 🛠️ CLI IP Purity Check (`scripts/vps0-ip-check.sh`)

```bash
bash scripts/vps0-ip-check.sh 1.1.1.1
bash scripts/vps0-ip-check.sh AS13335
```

Full visual report with 2x PNG export & 5-region live ping: **[https://vps0.cc/ipcheck](https://vps0.cc/ipcheck)**

---

## 🤝 Contribute & Star

- Missing your favorite VPS provider? [Submit a Provider Request](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=submit-provider.yml).
- Join our [Telegram Community](https://t.me/+EPmM0bqTmSJkNDk1) or set custom restock alerts on [VPS0.cc](https://vps0.cc/).
- If this tracker helps your self-hosting or DevOps workflow, please leave a **Star ⭐**!
"""


def render_subpage(title: str, subtitle: str, live_links: str, items: list[dict], updated_bj: str) -> str:
    return f"""# {title}

[⬅️ 返回总榜 README](../README.md) · [🌐 VPS0.cc 实时看板](https://vps0.cc/) · {live_links}

> **更新时间**：`{updated_bj}`（UTC+8）｜ **当前收录**：`{len(items)}` 款有货套餐

{subtitle}

{build_table(items, "zh")}
"""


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
        sections.append(
            f"## {heading}\n\n> 查看完整地区实时库存：[{url}]({url})\n\n{build_table(items, 'zh', limit=15)}\n"
        )
    body = "\n".join(sections)
    return f"""# 热门地区有货 VPS 实时精选（JP / HK / US / SG）

[⬅️ 返回总榜 README](../README.md) · [🌐 VPS0.cc 实时看板](https://vps0.cc/) · [🔥 捡漏区](https://vps0.cc/deals)

> **更新时间**：`{updated_bj}`（UTC+8）

{body}"""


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
        f"{BASE_URL}/api/stock?status=in&sort=default&page=1&pageSize=50",
    ]
    for idx, url in enumerate(primary_urls):
        if idx > 0:
            time.sleep(REQUEST_GAP_SECONDS)
        data = fetch_json(url, required=True)
        if data:
            summary = data.get("summary") or summary
            candidates.extend(data.get("items") or [])

    top50 = select_top50(candidates)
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

    regions_map: dict[str, list[dict]] = {}
    for code in ("JP", "HK", "US", "SG"):
        time.sleep(REQUEST_GAP_SECONDS)
        reg_data = fetch_json(f"{BASE_URL}/api/stock?status=in&region={code}&sort=default&page=1&pageSize=15", required=False)
        if reg_data and reg_data.get("items"):
            regions_map[code] = reg_data["items"]
        else:
            local_match = [x for x in candidates if (x.get("country") or "").upper() == code][:15]
            regions_map[code] = local_match or (prev.get("regions") or {}).get(code) or []

    now_utc = datetime.now(timezone.utc)
    now_bj = now_utc.astimezone(timezone(timedelta(hours=8)))
    updated_bj = now_bj.strftime("%Y-%m-%d %H:%M")
    updated_utc = now_utc.strftime("%Y-%m-%d %H:%M")

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    (ROOT / "README.md").write_text(
        render_zh_readme(summary, updated_bj, top50, cn_opt, native_ip, budget),
        encoding="utf-8",
    )
    (ROOT / "README_EN.md").write_text(
        render_en_readme(summary, updated_utc, top50, cn_opt, native_ip, budget),
        encoding="utf-8",
    )
    (DOCS_DIR / "cn-optimized.md").write_text(
        render_subpage(
            "三网优化线路有货 VPS Top 30（CN2 GIA / AS9929 / CMIN2 / HiNet）",
            "实时筛选中国大陆方向直连/回程优化且当前有货的 VPS 套餐，包含实测延迟参考。",
            "[CN2 GIA](https://vps0.cc/vps/cn2-gia) · [AS9929](https://vps0.cc/vps/as9929) · [CMIN2](https://vps0.cc/vps/cmin2) · [台湾 HiNet](https://vps0.cc/vps/tw-hinet)",
            cn_opt[:30],
            updated_bj,
        ),
        encoding="utf-8",
    )
    (DOCS_DIR / "native-ip.md").write_text(
        render_subpage(
            "原生 IP / 住宅家宽有货 VPS Top 30",
            "实时筛选自带原生 IP、双 ISP 或住宅家宽标签的在售套餐，适合 AI 服务、跨境业务与流媒体场景。建议下单后前往 [VPS0.cc/ipcheck](https://vps0.cc/ipcheck) 复测 IP 纯净度。",
            "[原生/家宽专题](https://vps0.cc/vps/native-ip) · [IP 纯净度检测](https://vps0.cc/ipcheck)",
            native_ip[:30],
            updated_bj,
        ),
        encoding="utf-8",
    )
    (DOCS_DIR / "budget-vps.md").write_text(
        render_subpage(
            "高性价比入门小鸡 Top 30（折合月付 ≤ ¥35）",
            "全周期折算等效月付不超过 ¥35 的实时有货 VPS 套餐精选。",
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

    snapshot = {
        "generatedAt": now_utc.isoformat(),
        "source": BASE_URL,
        "summary": summary,
        "top50": top50,
        "cnOptimized": cn_opt[:30],
        "nativeIp": native_ip[:30],
        "budget": budget[:30],
        "regions": regions_map,
    }
    SNAPSHOT_PATH.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(
        f"Updated successfully: top50={len(top50)}, cnOpt={len(cn_opt)}, "
        f"nativeIp={len(native_ip)}, budget={len(budget)}, available={summary.get('available')}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
