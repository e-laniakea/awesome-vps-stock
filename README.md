<p align="center">
  <a href="https://vps0.cc/">
    <img src="./assets/logo.svg" alt="VPS0.cc" width="72" height="72" />
  </a>
</p>

<h1 align="center">Awesome VPS Stock</h1>

<p align="center">
  Twice-daily verified <code>in-stock</code> VPS index across <strong>491 providers / 15203 plans</strong> (<strong>12375</strong> in stock as of <code>2026-12-30 08:34</code> UTC) — plus a one-line <code>curl vps0.cc/ip</code> purity checker and a free GitHub Actions stock watcher.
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
  <a href="https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml"><img src="https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml/badge.svg" alt="Auto Update"></a>
  <img src="https://img.shields.io/badge/Providers-491-1d4ed8?style=flat-square" alt="Providers">
  <img src="https://img.shields.io/badge/Plans-15203-0f766e?style=flat-square" alt="Plans">
  <img src="https://img.shields.io/badge/In%20Stock-12375-15803d?style=flat-square" alt="In Stock">
  <img src="https://img.shields.io/badge/Updated-2026--12--30%2008%3A34-475569?style=flat-square" alt="Updated">
</p>

---

## One-Line IP Purity Check

Run on any Linux / macOS / Windows terminal (pure `curl`, no local script execution required):

```bash
curl vps0.cc/ip                  # check your current exit IP
curl vps0.cc/ip/1.1.1.1          # check any IP, domain, or ASN (e.g. AS13335)
curl "vps0.cc/ip?md=1"           # forum-ready Markdown table (or ?json=1 / ?plain=1)
```

Windows PowerShell: `irm vps0.cc/ip` · Script flags: `bash <(curl -sL vps0.cc/ip.sh) [ip|domain|asn] [--md|--json|--plain]` · Web UI with 5-region ping: [vps0.cc/ipcheck](https://vps0.cc/ipcheck).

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

No server required — fork this repo and uncomment `schedule` in [`.github/workflows/watch-my-vps.yml`](./.github/workflows/watch-my-vps.yml) to poll `vps0.cc` hourly:

- **Variables**: `WATCH_REGION` (e.g. `JP`), `WATCH_MAX_CNY` (e.g. `35`), `WATCH_ROUTE` (e.g. `CN2 GIA`), `WATCH_QUERY`
- **Secrets**: `WEBHOOK_URL` (Discord / Feishu / DingTalk / Bark / generic) or `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID`
- **Open feeds**: [`data/snapshot.json`](./data/snapshot.json) (12h JSON snapshot) · [`feed.xml`](./feed.xml) (Atom RSS)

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

| # | Provider / Plan | Region | Specs | Network / IP | Monthly |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 1 | [MHYIDC](https://vps0.cc/provider/mhyidc) · [TW-HKG - 512M](https://vps0.cc/plan/store-mhyidc-14t7xvz) | HK | 1C 0.5G 10G | Native IP | **¥12.99**/mo |
| 2 | [丽萨主机](https://vps0.cc/provider/lisahost) · [美国9929精品网 - 美国原生ip](https://vps0.cc/plan/lisahost-66) | US | 1C 1G 10G · 400GB | AS9929 · Native IP | **¥24.92**/mo (¥299/yr) |
| 3 | [MHYIDC](https://vps0.cc/provider/mhyidc) · [TW-HKG - 1024M](https://vps0.cc/plan/store-mhyidc-vtmmox) | HK | 2C 1G 20G | Native IP | **¥25.99**/mo |
| 4 | [桔子数据](https://vps0.cc/provider/95vps) · [德国双ISP住宅云主机◆2核 2GB A型](https://vps0.cc/plan/95vps-8xjyty) | DE | 2C 2G 40G · Unl. | Residential · Dual-ISP | **¥30**/mo |
| 5 | [丽萨主机](https://vps0.cc/provider/lisahost) · [美国4837三网大陆回程优化 - 双ISP家宽住宅美国原生…](https://vps0.cc/plan/lisahost-52) | US | 1C 1G 10G · 600GB | AS4837 · CN Opt | **¥33.25**/mo (¥399/yr) |
| 6 | [丽萨主机](https://vps0.cc/provider/lisahost) · [【特价年付】美国芝加哥双isp家宽住宅原生VPS - 特价…](https://vps0.cc/plan/lisahost-176) | US | 1C 1G 10G · 600GB | Residential · Dual-ISP | **¥33.25**/mo (¥399/yr) |
| 7 | [丽萨主机](https://vps0.cc/provider/lisahost) · [美国纽约双isp家宽住宅原生VPS - 特价年付版](https://vps0.cc/plan/lisahost-155) | US | 1C 1G 10G · 600GB | Residential · Dual-ISP | **¥33.25**/mo (¥399/yr) |
| 8 | [丽萨主机](https://vps0.cc/provider/lisahost) · [美国芝加哥双isp家宽住宅原生VPS - 特价年付版](https://vps0.cc/plan/lisahost-161) | US | 1C 1G 10G · 600GB | Residential · Dual-ISP | **¥33.25**/mo (¥399/yr) |
| 9 | [丽萨主机](https://vps0.cc/provider/lisahost) · [【特价年付】美国纽约双isp家宽住宅原生VPS - 特价年…](https://vps0.cc/plan/lisahost-170) | US | 1C 1G 10G · 600GB | Residential · Dual-ISP | **¥33.25**/mo (¥399/yr) |
| 10 | [桔子数据](https://vps0.cc/provider/95vps) · [德国双ISP住宅云主机◆2核 2GB 500Mbps](https://vps0.cc/plan/95vps-1rpkqsw) | DE | 2C 2G 40G · 500G | Residential · Dual-ISP | **¥36**/mo |

</details>

---

## Top 50 Best-Value In-Stock Plans (<= ¥120/mo)

Standard IPv4 plans only, capped at 2 plans per provider. Full live catalog & provider reviews at [vps0.cc](https://vps0.cc/).

| # | Provider / Plan | Region | Specs | Network / IP | Monthly |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 1 | [Servitro](https://vps0.cc/provider/servitro) · [$1 Server](https://vps0.cc/plan/expwh-servitro-sku-53) | DE | 1C 1G 10G · 1 TB | — | **¥6.67**/mo ($12/yr) |
| 2 | [TNAHosting](https://vps0.cc/provider/tnahosting) · [SSD KVM 1GB](https://vps0.cc/plan/sheet-tnahosting-ssd-kvm-1gb-2-1-30-yr) | Global | 2C 1G 30G · 15 TB | — | **¥8.9**/mo ($16/yr) |
| 3 | [ITLDC](https://vps0.cc/provider/itldc) · [SOF HD VDS 100G](https://vps0.cc/plan/sheet-itldc-sof-hd-vds-100g-eu2-sof-1-0-5-100-mo) | BG · Sofia | 1C 0.5G 100G | 400ms | **¥9.47**/mo (€1.33/mo) |
| 4 | [SoftShellWeb](https://vps0.cc/provider/softshellweb) · [LXC - One](https://vps0.cc/plan/store-softshellweb-jfebw5) | US | 1C 1G 20G · 1500 GB | Ded. IP | **¥9.98**/mo (from $17.95/yr) |
| 5 | [Adapt Cloud](https://vps0.cc/provider/adaptcloud) · [VPS A1 · EPYC (20% vCPU)](https://vps0.cc/plan/adaptcloud-vps-loc4-epyc-20-a1) | DE | 1C 1G 20G · 2 TB/mo | NTT | **¥11.01**/mo ($1.65/mo) |
| 6 | [DediOne](https://vps0.cc/provider/dedione) · [20250927-KC-Special-20.99](https://vps0.cc/plan/store-dedione-1t0dfig) | US | 2G 40G · 4TB | — | **¥11.67**/mo ($20.99/yr) |
| 7 | [稳爱云](https://vps0.cc/provider/wenaiyun) · [美国4837 [限时购]](https://vps0.cc/plan/wenaiyun-1m54l2t) | US | 1C 1G 20G · 200G | AS4837 | **¥13.33**/mo (from ¥160/yr) |
| 8 | [Adapt Cloud](https://vps0.cc/provider/adaptcloud) · [VPS A1 · EPYC (20% vCPU)](https://vps0.cc/plan/adaptcloud-vps-loc5-epyc-20-a1) | BG | 1C 1G 20G · 2 TB/mo | — | **¥13.35**/mo ($2/mo) |
| 9 | [UpNet](https://vps0.cc/provider/upnet) · [VIETNAM SSD 1](https://vps0.cc/plan/sheet-upnet-vietnam-ssd-1-1-1-20-mo) | VN | 1C 1G 20G · 2 TB | — | **¥13.35**/mo ($2/mo) |
| 10 | [SoftShellWeb](https://vps0.cc/provider/softshellweb) · [LXC - Two](https://vps0.cc/plan/store-softshellweb-h3kg9r) | US | 2C 2G 30G · 2500 GB | Ded. IP | **¥13.88**/mo (from $24.95/yr) |

<details>
<summary>Show #11 – #50 (50 plans total · <a href="./docs/top50.md">Full Page</a>)</summary>

| # | Provider / Plan | Region | Specs | Network / IP | Monthly |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 11 | [Webdock](https://vps0.cc/provider/webdock) · [VPS Essential](https://vps0.cc/plan/webdock-vps-xeon-essential-2025-dk) | DK | 1C 2G 15G · 1 TB | — | **¥15.31**/mo (€2.15/mo) |
| 12 | [梦云互联](https://vps0.cc/provider/mengyun) · [年费特惠【4-4】](https://vps0.cc/plan/mengyun-1jr5qlo) | Global | 4C 4G 50G · Unl. | — | **¥16.58**/mo (from ¥199/yr) |
| 13 | [Chunkserve](https://vps0.cc/provider/chunkserve) · [Xeon Standard 2](https://vps0.cc/plan/expwh-chunkserve-sku-13) | NL | 2C 2G 25G · 5TB | — | **¥17.73**/mo (from €2.49/mo) |
| 14 | [KhanWebHost](https://vps0.cc/provider/khanwebhost) · [CA-V4 xmas](https://vps0.cc/plan/store-khanwebhost-17hvkpl) | CA | 4G 50G · 2 TB | — | **¥20.02**/mo (from $3/mo) |
| 15 | [Cherry Servers](https://vps0.cc/provider/cherryservers) · [Cloud VPS 1 (Gen 2)](https://vps0.cc/plan/social-cherryservers-899-1) | LT | 1C 1G 20G · 1TB | — | **¥21.36**/mo (from €3/mo) |
| 16 | [Infomaniak](https://vps0.cc/provider/infomaniak) · [VPS Lite · 1 vCPU / 2 GB / 20…](https://vps0.cc/plan/infomaniak-lite-1cpu-2gb-20gb) | CH | 1C 2G 20G · 500 Mbit/s | — | **¥22.49**/mo (CHF 105.05/3yr) |
| 17 | [HOSTAFRICA](https://vps0.cc/provider/hostafrica) · [Linux Cloud C1](https://vps0.cc/plan/hostafrica-south-africa-c1) | ZA | 1C 1G 20G · Unl. | — | **¥24.31**/mo (R65/mo) |
| 18 | [UQIDC](https://vps0.cc/provider/uqidc) · [SLC-1G](https://vps0.cc/plan/uqidc-1hhpzo7) | US | 1C 1G 500G · 2TB | — | **¥25**/mo |
| 19 | [KAGOYA CLOUD VPS](https://vps0.cc/provider/kagoya) · [NVMe 2GB](https://vps0.cc/plan/kagoya-nvme-2gb) | JP | 2C 2G 200G | — | **¥29.32**/mo (JP¥8580/yr) |
| 20 | [烟火云](https://vps0.cc/provider/yanhuoidc) · [德国9929云 \| 2核-2G-1024M](https://vps0.cc/plan/yanhuoidc-1moeseo) | DE | 2C 2G 60G · 500G | AS9929 · 428ms | **¥30**/mo |
| 21 | [稳爱云](https://vps0.cc/provider/wenaiyun) · [香港CN2 GIA 弹性 [大宽带] 2区](https://vps0.cc/plan/wenaiyun-dwozge) | HK | 1C 1G 20G · 10-20M | CN2 GIA · CN2 | **¥30**/mo |
| 22 | [Vultr](https://vps0.cc/provider/vultr) · [vc2-1c-1gb](https://vps0.cc/plan/vultr-mex-vc2-1c-1gb) | MX · Mexico City | 1C 1G 25G · 1024 GB | — | **¥33.37**/mo ($5/mo) |
| 23 | [不二云](https://vps0.cc/provider/cb2) · [ECS·日本精品.大带宽](https://vps0.cc/plan/cb2-1r5np74) | JP | 1C 1G 500G · 500G | — | **¥35**/mo |
| 24 | [桔子数据](https://vps0.cc/provider/95vps) · [香港优化CN2云-A型](https://vps0.cc/plan/95vps-j666xm) | HK | 2C 2G 30G · 10Mbps | CN2 · 73ms | **¥30**/mo |
| 25 | [UQIDC](https://vps0.cc/provider/uqidc) · [Platinum 8259CL](https://vps0.cc/plan/uqidc-1y45evk) | Global | 1C 1G 20G | — | **¥9**/mo |
| 26 | [Innova Communicat…](https://vps0.cc/provider/innovacommunications) · [1GB-1C](https://vps0.cc/plan/store-innovacommunications-66ok0r) | Global | 1C 1G 10G · 150mbps | — | **¥9.38**/mo (£1.1/mo) |
| 27 | [Hostodo](https://vps0.cc/provider/hostodo) · [EPYC-1G1C16GN](https://vps0.cc/plan/sheet-hostodo-epyc-1g1c16gn-1-1-20-yr) | Global | 1C 1G 20G · 3072GB | — | **¥11.12**/mo ($20/yr) |
| 28 | [HostEONS](https://vps0.cc/provider/hosteons) · [Gigabit KVM VPS 1](https://vps0.cc/plan/expwh-hosteons-sku-77) | Global | 1C 1G 10G · 1 TB | — | **¥11.68**/mo (from $21/yr) |
| 29 | [HostFactor](https://vps0.cc/provider/hostfactor) · [NVMe SSD 10 GB](https://vps0.cc/plan/sheet-hostfactor-nvme-ssd-10-gb-1-1-10-mo) | Global | 1C 1G 10G · 1 TB | — | **¥11.82**/mo (€1.66/mo) |
| 30 | [Caliber Node](https://vps0.cc/provider/calibernode) · [VPS 1](https://vps0.cc/plan/sheet-calibernode-vps-1-1-1-10-qtr) | Global | 1C 1G 10G · 1 TB | — | **¥12.68**/mo ($5.7/qtr) |
| 31 | [MHYIDC](https://vps0.cc/provider/mhyidc) · [TW-HKG - 512M](https://vps0.cc/plan/store-mhyidc-14t7xvz) | HK | 1C 0.5G 10G | Native IP | **¥12.99**/mo |
| 32 | [Lamhosting](https://vps0.cc/provider/lamhosting) · [HKLR-Zero](https://vps0.cc/plan/store-lamhosting-pqq8tv) | HK | 1C 0.5G 10G · 512G 1-way | — | **¥12.99**/mo |
| 33 | [TNAHosting](https://vps0.cc/provider/tnahosting) · [SSD KVM 2GB](https://vps0.cc/plan/sheet-tnahosting-ssd-kvm-2gb-2-2-50-yr) | Global | 2C 2G 50G · 20 TB | — | **¥13.35**/mo ($24/yr) |
| 34 | [HostEONS](https://vps0.cc/provider/hosteons) · [RYZEN 512 MB](https://vps0.cc/plan/expwh-hosteons-sku-119) | US | 1C 0.5G 10G · 500 GB | — | **¥13.35**/mo (from $24/yr) |
| 35 | [DediOne](https://vps0.cc/provider/dedione) · [20260520-LAX.VPS.CN.2C2G40G-S…](https://vps0.cc/plan/store-dedione-1g705go) | US | 2G 40G · 200Mbps | 258ms | **¥14.46**/mo ($25.99/yr) |
| 36 | [Lycheen](https://vps0.cc/provider/lycheen) · [US-SLC Lite V1 Tall](https://vps0.cc/plan/expwh-lycheen-sku-45) | US | 1C 1G 10G · 1 Gbps | BGP · 309ms | **¥14.8**/mo |
| 37 | [RackNerd](https://vps0.cc/provider/racknerd) · [KVM · 512 MB RAM](https://vps0.cc/plan/racknerd-kvm-512mb) | Global | 1C 0.5G 30G · 500 GB | — | **¥15.01**/mo ($26.99/yr) |
| 38 | [Bumboohost](https://vps0.cc/provider/bumboohost) · [BUMBOO#1-1](https://vps0.cc/plan/store-bumboohost-vqpogp) | Global | 1C 1G 20G · 200Mbps | — | **¥15.42**/mo (VND 60000/mo) |
| 39 | [彩豆云](https://vps0.cc/provider/caidouyun) · [洛杉矶小弹性](https://vps0.cc/plan/caidouyun-18yzkex) | US | 1C 1G 60G · 100-200Mbps | — | **¥16**/mo |
| 40 | [FREAKHOSTING](https://vps0.cc/provider/freakhosting) · [Budget BVPS-1 (EPYC)](https://vps0.cc/plan/freakhosting-budget-1-us-los-angeles) | US | 1C 1G 25G · Unl. (Fair… | — | **¥17.73**/mo (€2.49/mo) |
| 41 | [BackWaves](https://vps0.cc/provider/backwaves) · [LAX \| BGP \| Global 01](https://vps0.cc/plan/expwh-backwaves-sku-15) | US | 2C 2G 15G · 1000 Mbps | BGP · Static IP · 321ms | **¥17.8**/mo (from HK$20.9/mo) |
| 42 | [彩豆云](https://vps0.cc/provider/caidouyun) · [洛杉矶2H2G](https://vps0.cc/plan/caidouyun-1qvfred) | US | 2C 2G 60G · 100Mbps | — | **¥20**/mo |
| 43 | [轻云互联](https://vps0.cc/provider/qingyunl) · [美国·晓](https://vps0.cc/plan/qingyunl-sku-209) | US | 0.5G 40G · Unl. | CN2 GIA · CN2 | **¥22**/mo |
| 44 | [LunaNode](https://vps0.cc/provider/lunanode) · [m.1s](https://vps0.cc/plan/sheet-lunanode-m-1s-toronto-1-1-15-mo) | CA · Toronto | 1C 1G 15G · 1000 GB | 334ms | **¥23.36**/mo ($3.5/mo) |
| 45 | [丽萨主机](https://vps0.cc/provider/lisahost) · [美国9929精品网 - 美国原生ip](https://vps0.cc/plan/lisahost-66) | US | 1C 1G 10G · 400GB | AS9929 · Native IP | **¥24.92**/mo (¥299/yr) |
| 46 | [轻云互联](https://vps0.cc/provider/qingyunl) · [美国·御](https://vps0.cc/plan/qingyunl-sku-210) | US | 1G 70G · Unl. | CN2 GIA · CN2 | **¥29**/mo |
| 47 | [丽萨主机](https://vps0.cc/provider/lisahost) · [美国4837三网大陆回程优化 - 双ISP家宽住宅美国原生…](https://vps0.cc/plan/lisahost-52) | US | 1C 1G 10G · 600GB | AS4837 · CN Opt | **¥33.25**/mo (¥399/yr) |
| 48 | [烟火云](https://vps0.cc/provider/yanhuoidc) · [美国CN2云 \| 2核-2G-500M](https://vps0.cc/plan/yanhuoidc-1ttav56) | US | 2C 2G 60G · 512G | CN2 · 297ms | **¥35**/mo |
| 49 | [Lycheen](https://vps0.cc/provider/lycheen) · [HK v1 Lite Micro](https://vps0.cc/plan/expwh-lycheen-sku-70) | HK | 1G 5G · 1 Gbps | BGP · 238ms | **¥14.8**/mo |
| 50 | [Zenyx](https://vps0.cc/provider/zenyx) · [Cloud 4](https://vps0.cc/plan/zenyx-cloud-4) | FR | 2C 4G 80G · Unl. (Fair… | — | **¥35.52**/mo (€4.99/mo) |

</details>

---

## Recent Movers

> Full log: [docs/daily-movers.md](./docs/daily-movers.md) · RSS: `https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/feed.xml`

- **Restock** · Cherry Servers `Cloud VPS 1 (Gen 2)` (SG) — **¥21.36/mo** · [View](https://vps0.cc/plan/social-cherryservers-899-4)
- **Restock** · 慈云数据 `香港CN2+CTG精品十一区` (HK) — **¥35.00/mo** · [View](https://vps0.cc/plan/zovps-1cukgh8)
- **Restock** · 慈云数据 `香港CN2+CTG精品十区` (HK) — **¥35.00/mo** · [View](https://vps0.cc/plan/zovps-1sjhnxs)
- **Restock** · 丽萨主机 (LisaHost) `越南双ISP原生住宅家宽IP VPS - 特价年付版` (VN) — **¥58.25/mo** · [View](https://vps0.cc/plan/lisahost-196)
- **Restock** · 丽萨主机 (LisaHost) `香港iCable双ISP原生住宅IP VPS - 特价年付版` (HK) — **¥58.25/mo** · [View](https://vps0.cc/plan/lisahost-188)

---

## Providers & Community

- Hosting providers can submit public pricing pages or JSON feeds via [Submit Provider](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=submit-provider.yml) (already integrated via Issues: TovaHub, Zenyx, Adapt Cloud, FREAKHOSTING — 491 providers tracked).
- Share benchmarks / IP reports: [Benchmark Report](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=benchmark-report.yml) · [Discussions](https://github.com/e-laniakea/awesome-vps-stock/discussions) · [Telegram](https://t.me/+EPmM0bqTmSJkNDk1)

Data synced from [vps0.cc](https://vps0.cc/); always verify final pricing and stock at checkout.
