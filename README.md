# Awesome VPS Stock

**[简体中文](./README_ZH.md)** · [vps0.cc](https://vps0.cc/) · [Providers](https://vps0.cc/providers) · [Deals](https://vps0.cc/deals) · [IP Check](https://vps0.cc/ipcheck) · [Reviews](https://vps0.cc/reviews) · [Atom RSS](./feed.xml)

[![Auto Update](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml/badge.svg)](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml)
![Providers](https://img.shields.io/badge/Providers-542-1d4ed8?style=flat-square)
![Plans](https://img.shields.io/badge/Plans-13688-0f766e?style=flat-square)
![In Stock](https://img.shields.io/badge/In%20Stock-10787-15803d?style=flat-square)
![Updated](https://img.shields.io/badge/Updated-2026--12--21%2012%3A45-475569?style=flat-square)

Twice-daily verified `in-stock` VPS index across **542 providers / 13688 plans** (**10787** in stock as of `2026-12-21 12:45` UTC), normalized to monthly cost — plus a one-line SSH IP purity checker and a free GitHub Actions stock watcher.

For live filtering, price history, and provider reviews, use **[vps0.cc](https://vps0.cc/)**.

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
│ Risk       ██░░░░░░░░  18/100 · Low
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
| 1 | [MHYIDC](https://vps0.cc/providers/mhyidc) · [TW-HKG - 512M](https://vps0.cc/#overview?plan=store-mhyidc-14t7xvz) | HK | 1C 0.5G 10G | Native IP | **¥12.99**/mo |
| 2 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HiNet-A](https://vps0.cc/#overview?plan=lamhosting-hinet-a) | TW | 1C 1G 20G · 1T 1-way | HiNet · Dynamic IP | **¥15.99**/mo |
| 3 | [MikuNetwork](https://vps0.cc/providers/mikunetwork) · [HKG Pro Special](https://vps0.cc/#overview?plan=expwh-mikunetwork-sku-42) | HK | 1C 0.5G 5G · 1Gbps | NAT · Native IP | **¥17**/mo (HK$60/qtr) |
| 4 | [MikuNetwork](https://vps0.cc/providers/mikunetwork) · [TWN Lite Small](https://vps0.cc/#overview?plan=expwh-mikunetwork-sku-118) | TW | 1G 10G · 1Gbps | NAT · Native IP | **¥21.07**/mo (HK$24.8/mo) |
| 5 | [丽萨主机](https://vps0.cc/providers/lisahost) · [美国9929精品网 - 美国原生ip](https://vps0.cc/#overview?plan=lisahost-66) | US | 1C 1G 10G · 400GB | AS9929 · Native IP | **¥24.92**/mo (¥299/yr) |
| 6 | [MHYIDC](https://vps0.cc/providers/mhyidc) · [TW-HKG - 1024M](https://vps0.cc/#overview?plan=store-mhyidc-vtmmox) | HK | 2C 1G 20G | Native IP | **¥25.99**/mo |
| 7 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HiNet-B](https://vps0.cc/#overview?plan=lamhosting-hinet-b) | TW | 2C 2G 20G · 2T 1-way | HiNet · Dynamic IP | **¥29.99**/mo |
| 8 | [丽萨主机](https://vps0.cc/providers/lisahost) · [美国4837三网大陆回程优化 - 双ISP家宽住宅美国原生…](https://vps0.cc/#overview?plan=lisahost-52) | US | 1C 1G 10G · 600GB | AS4837 · CN Opt | **¥33.25**/mo (¥399/yr) |
| 9 | [丽萨主机](https://vps0.cc/providers/lisahost) · [【特价年付】美国芝加哥双isp家宽住宅原生VPS - 特价…](https://vps0.cc/#overview?plan=lisahost-176) | US | 1C 1G 10G · 600GB | Residential · Dual-ISP | **¥33.25**/mo (¥399/yr) |
| 10 | [丽萨主机](https://vps0.cc/providers/lisahost) · [美国纽约双isp家宽住宅原生VPS - 特价年付版](https://vps0.cc/#overview?plan=lisahost-155) | US | 1C 1G 10G · 600GB | Residential · Dual-ISP | **¥33.25**/mo (¥399/yr) |

</details>

---

## Top 50 Best-Value In-Stock Plans (<= ¥120/mo)

Standard IPv4 plans only, capped at 2 plans per provider. Full live catalog & provider reviews at [vps0.cc](https://vps0.cc/).

| # | Provider / Plan | Region | Specs | Network / IP | Monthly |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 1 | [Servitro](https://vps0.cc/providers/servitro) · [$1 Server](https://vps0.cc/#overview?plan=expwh-servitro-sku-53) | DE | 1C 1G 10G · 1 TB | — | **¥6.65**/mo ($12/yr) |
| 2 | [梦云互联](https://vps0.cc/providers/mengyun) · [新用户年费特惠【2-2】](https://vps0.cc/#overview?plan=mengyun-1cb74j7) | Global | 2C 2G 40G · Unl. | — | **¥8.25**/mo (from ¥99/yr) |
| 3 | [TNAHosting](https://vps0.cc/providers/tnahosting) · [SSD KVM 1GB](https://vps0.cc/#overview?plan=sheet-tnahosting-ssd-kvm-1gb-2-1-30-yr) | Global | 2C 1G 30G · 15 TB | — | **¥8.87**/mo ($16/yr) |
| 4 | [ITLDC](https://vps0.cc/providers/itldc) · [SOF HD VDS 100G](https://vps0.cc/#overview?plan=sheet-itldc-sof-hd-vds-100g-eu2-sof-1-0-5-100-mo) | BG · Sofia | 1C 0.5G 100G | 400ms | **¥9.66**/mo (€1.33/mo) |
| 5 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) · [LXC - One](https://vps0.cc/#overview?plan=store-softshellweb-jfebw5) | US | 1C 1G 20G · 1500 GB | Ded. IP | **¥9.95**/mo (from $17.95/yr) |
| 6 | [UpNet](https://vps0.cc/providers/upnet) · [VIETNAM SSD 1](https://vps0.cc/#overview?plan=sheet-upnet-vietnam-ssd-1-1-1-20-mo) | VN | 1C 1G 20G · 2 TB | — | **¥13.31**/mo ($2/mo) |
| 7 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [美国4837 [限时购]](https://vps0.cc/#overview?plan=wenaiyun-1m54l2t) | US | 1C 1G 20G · 200G | AS4837 | **¥13.33**/mo (from ¥160/yr) |
| 8 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) · [LXC - Two](https://vps0.cc/#overview?plan=store-softshellweb-h3kg9r) | US | 2C 2G 30G · 2500 GB | Ded. IP | **¥13.84**/mo (from $24.95/yr) |
| 9 | [CloudCone](https://vps0.cc/providers/cloudcone) · [SSD VPS 1](https://vps0.cc/#overview?plan=cloudcone-ssd-vps-1) | US | 2C 1G 30G · 4 TB | — | **¥14.42**/mo (from $26/yr) |
| 10 | [Webdock](https://vps0.cc/providers/webdock) · [VPS Essential](https://vps0.cc/#overview?plan=webdock-vps-xeon-essential-2025-dk) | DK | 1C 2G 15G · 1 TB | — | **¥15.62**/mo (€2.15/mo) |

<details>
<summary>Show #11 – #50 (50 plans total · <a href="./docs/top50.md">Full Page</a>)</summary>

| # | Provider / Plan | Region | Specs | Network / IP | Monthly |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 11 | [Chunkserve](https://vps0.cc/providers/chunkserve) · [Xeon Standard 2](https://vps0.cc/#overview?plan=expwh-chunkserve-sku-13) | NL | 2C 2G 25G · 5TB | — | **¥18.09**/mo (from €2.49/mo) |
| 12 | [KhanWebHost](https://vps0.cc/providers/khanwebhost) · [CA-V4 xmas](https://vps0.cc/#overview?plan=store-khanwebhost-17hvkpl) | CA | 4G 50G · 2 TB | — | **¥19.96**/mo (from $3/mo) |
| 13 | [Infomaniak](https://vps0.cc/providers/infomaniak) · [VPS Lite · 1 vCPU / 2 GB / 20…](https://vps0.cc/#overview?plan=infomaniak-lite-1cpu-2gb-20gb) | CH | 1C 2G 20G · 500 Mbit/s | — | **¥21.41**/mo (CHF 32.4/yr) |
| 14 | [FreakHosting](https://vps0.cc/providers/freakhosting) · [BVPS-2](https://vps0.cc/#overview?plan=sheet-freakhosting-bvps-2-frankfurt-2-2-50-mo) | DE · Frankfurt | 2C 2G 50G · 10Gbps | — | **¥21.72**/mo (€2.99/mo) |
| 15 | [Cherry Servers](https://vps0.cc/providers/cherryservers) · [Cloud VPS 1 (Gen 2)](https://vps0.cc/#overview?plan=social-cherryservers-899-1) | LT | 1C 1G 20G · 1TB | — | **¥21.79**/mo (from €3/mo) |
| 16 | [HOSTAFRICA](https://vps0.cc/providers/hostafrica) · [Linux Cloud C1](https://vps0.cc/#overview?plan=hostafrica-south-africa-c1) | ZA | 1C 1G 20G · Unl. | — | **¥24.89**/mo (R65/mo) |
| 17 | [HostDZire](https://vps0.cc/providers/hostdzire) · [IN Cloud VPS #1](https://vps0.cc/#overview?plan=sheet-hostdzire-in-cloud-vps-1-in-cloud-1-2-25-mo) | IN · Mumbai | 1C 2G 25G · 1TB | — | **¥25.09**/mo (₹349/mo) |
| 18 | [KAGOYA CLOUD VPS](https://vps0.cc/providers/kagoya) · [NVMe 2GB](https://vps0.cc/#overview?plan=kagoya-nvme-2gb) | JP | 2C 2G 200G | — | **¥29.8**/mo (JP¥8580/yr) |
| 19 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [德国9929云 \| 2核-2G-1024M](https://vps0.cc/#overview?plan=yanhuoidc-1moeseo) | DE | 2C 2G 60G · 500G | AS9929 · 428ms | **¥30**/mo |
| 20 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [香港CN2 GIA 弹性 [大宽带] 2区](https://vps0.cc/#overview?plan=wenaiyun-dwozge) | HK | 1C 1G 20G · 10-20M | CN2 GIA · CN2 | **¥30**/mo |
| 21 | [Vultr](https://vps0.cc/providers/vultr) · [vc2-1c-1gb](https://vps0.cc/#overview?plan=vultr-mex-vc2-1c-1gb) | MX · Mexico City | 1C 1G 25G · 1024 GB | — | **¥33.27**/mo ($5/mo) |
| 22 | [不二云](https://vps0.cc/providers/cb2) · [ECS·日本精品.大带宽](https://vps0.cc/#overview?plan=cb2-1r5np74) | JP | 1C 1G 500G · 500G | — | **¥35**/mo |
| 23 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [日本轻量云 \| 2核-2G-10M](https://vps0.cc/#overview?plan=yanhuoidc-at7ytw) | JP | 2C 2G 40G · 10M | 118ms | **¥24**/mo |
| 24 | [BackWaves](https://vps0.cc/providers/backwaves) · [TKY \| BGP \| IIJ 01](https://vps0.cc/#overview?plan=expwh-backwaves-sku-7) | JP | 2C 2G 15G · 1000 Mbps | IIJ · BGP · 71ms | **¥33.91**/mo (from HK$39.9/mo) |
| 25 | [Innova Communicat…](https://vps0.cc/providers/innovacommunications) · [1GB-1C](https://vps0.cc/#overview?plan=store-innovacommunications-66ok0r) | Global | 1C 1G 10G · 150mbps | — | **¥8.7**/mo (£1/mo) |
| 26 | [UQIDC](https://vps0.cc/providers/uqidc) · [Platinum 8259CL](https://vps0.cc/#overview?plan=uqidc-1y45evk) | Global | 1C 1G 20G | — | **¥9**/mo |
| 27 | [UQIDC](https://vps0.cc/providers/uqidc) · [洛杉矶DC1-1G](https://vps0.cc/#overview?plan=uqidc-17xszd2) | US | 1C 1G 10G · 1TB | — | **¥10.42**/mo (from ¥125/yr) |
| 28 | [Hostodo](https://vps0.cc/providers/hostodo) · [EPYC-1G1C16GN](https://vps0.cc/#overview?plan=sheet-hostodo-epyc-1g1c16gn-1-1-20-yr) | Global | 1C 1G 20G · 3072GB | — | **¥11.09**/mo ($20/yr) |
| 29 | [DediOne](https://vps0.cc/providers/dedione) · [20250927-KC-Special-20.99](https://vps0.cc/#overview?plan=store-dedione-1t0dfig) | US | 2G 40G · 4TB | — | **¥11.64**/mo ($20.99/yr) |
| 30 | [HostEONS](https://vps0.cc/providers/hosteons) · [Gigabit KVM VPS 1](https://vps0.cc/#overview?plan=expwh-hosteons-sku-77) | Global | 1C 1G 10G · 1 TB | — | **¥11.65**/mo (from $21/yr) |
| 31 | [HostFactor](https://vps0.cc/providers/hostfactor) · [NVMe SSD 10 GB](https://vps0.cc/#overview?plan=sheet-hostfactor-nvme-ssd-10-gb-1-1-10-mo) | Global | 1C 1G 10G · 1 TB | — | **¥12.06**/mo (€1.66/mo) |
| 32 | [OrangeVPS](https://vps0.cc/providers/orangevps) · [BF26-1](https://vps0.cc/#overview?plan=store-orangevps-klvsk3) | Global | 1C 2G 20G · 1 TB | — | **¥12.11**/mo (from $1.82/mo) |
| 33 | [Caliber Node](https://vps0.cc/providers/calibernode) · [VPS 1](https://vps0.cc/#overview?plan=sheet-calibernode-vps-1-1-1-10-qtr) | Global | 1C 1G 10G · 1 TB | — | **¥12.64**/mo ($5.7/qtr) |
| 34 | [MHYIDC](https://vps0.cc/providers/mhyidc) · [TW-HKG - 512M](https://vps0.cc/#overview?plan=store-mhyidc-14t7xvz) | HK | 1C 0.5G 10G | Native IP | **¥12.99**/mo |
| 35 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HKLR-Zero](https://vps0.cc/#overview?plan=store-lamhosting-pqq8tv) | HK | 1C 0.5G 10G · 512G 1-way | — | **¥12.99**/mo |
| 36 | [TNAHosting](https://vps0.cc/providers/tnahosting) · [SSD KVM 2GB](https://vps0.cc/#overview?plan=sheet-tnahosting-ssd-kvm-2gb-2-2-50-yr) | Global | 2C 2G 50G · 20 TB | — | **¥13.31**/mo ($24/yr) |
| 37 | [HostEONS](https://vps0.cc/providers/hosteons) · [RYZEN 512 MB](https://vps0.cc/#overview?plan=expwh-hosteons-sku-119) | US | 1C 0.5G 10G · 500 GB | — | **¥13.31**/mo (from $24/yr) |
| 38 | [DediOne](https://vps0.cc/providers/dedione) · [20260520-LAX.VPS.CN.2C2G40G-S…](https://vps0.cc/#overview?plan=store-dedione-1g705go) | US | 2G 40G · 200Mbps | 258ms | **¥14.41**/mo ($25.99/yr) |
| 39 | [Lycheen](https://vps0.cc/providers/lycheen) · [US-SLC Lite V1 Tall](https://vps0.cc/#overview?plan=expwh-lycheen-sku-45) | US | 1C 1G 10G · 1 Gbps | BGP · 309ms | **¥14.8**/mo |
| 40 | [NoSLA Cloud](https://vps0.cc/providers/noslacloud) · [洛杉矶-26冬-小杯](https://vps0.cc/#overview?plan=noslacloud-x267c7) | US | 1C 0.75G 7G · 300 GB | — | **¥14.92**/mo (¥179/yr) |
| 41 | [RackNerd](https://vps0.cc/providers/racknerd) · [KVM · 512 MB RAM](https://vps0.cc/#overview?plan=racknerd-kvm-512mb) | Global | 1C 0.5G 30G · 500 GB | — | **¥14.97**/mo ($26.99/yr) |
| 42 | [Bumboohost](https://vps0.cc/providers/bumboohost) · [BUMBOO#1-1](https://vps0.cc/#overview?plan=store-bumboohost-vqpogp) | Global | 1C 1G 20G · 200Mbps | — | **¥15.45**/mo (VND 60000/mo) |
| 43 | [彩豆云](https://vps0.cc/providers/caidouyun) · [洛杉矶小弹性](https://vps0.cc/#overview?plan=caidouyun-18yzkex) | US | 1C 1G 60G · 100-200Mbps | — | **¥16**/mo |
| 44 | [彩豆云](https://vps0.cc/providers/caidouyun) · [洛杉矶2H2G](https://vps0.cc/#overview?plan=caidouyun-1qvfred) | US | 2C 2G 60G · 100Mbps | — | **¥20**/mo |
| 45 | [KAGOYA CLOUD VPS](https://vps0.cc/providers/kagoya) · [NVMe 1GB](https://vps0.cc/#overview?plan=kagoya-nvme-1gb) | JP | 1C 1G 100G | — | **¥21.09**/mo (JP¥6072/yr) |
| 46 | [轻云互联](https://vps0.cc/providers/qingyunl) · [美国·晓](https://vps0.cc/#overview?plan=qingyunl-sku-209) | US | 0.5G 40G · Unl. | CN2 GIA · CN2 | **¥22**/mo |
| 47 | [LunaNode](https://vps0.cc/providers/lunanode) · [m.1s](https://vps0.cc/#overview?plan=sheet-lunanode-m-1s-toronto-1-1-15-mo) | CA · Toronto | 1C 1G 15G · 1000 GB | 334ms | **¥23.29**/mo ($3.5/mo) |
| 48 | [CloudCone](https://vps0.cc/providers/cloudcone) · [SSD VPS 2](https://vps0.cc/#overview?plan=cloudcone-ssd-vps-2) | US | 4C 2G 60G · 7 TB | — | **¥24.4**/mo (from $44/yr) |
| 49 | [Servitro](https://vps0.cc/providers/servitro) · [Virtual-1](https://vps0.cc/#overview?plan=expwh-servitro-sku-1) | DE | 1C 4G 25G · 1 TB | — | **¥24.4**/mo ($44/yr) |
| 50 | [丽萨主机](https://vps0.cc/providers/lisahost) · [美国9929精品网 - 美国原生ip](https://vps0.cc/#overview?plan=lisahost-66) | US | 1C 1G 10G · 400GB | AS9929 · Native IP | **¥24.92**/mo (¥299/yr) |

</details>

---

## Recent Movers

> Full log: [docs/daily-movers.md](./docs/daily-movers.md) · RSS: `https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/feed.xml`

- **Deal** · RackNerd `1 GB KVM VPS` — **¥12.19/mo** ($21.99/yr) · [Deal](https://vps0.cc/deals?q=RackNerd)
- **Deal** · LuraHosting `VPS Starter` — **¥75.55/mo** (BRL 54.4/mo promo) · [Deal](https://vps0.cc/deals?q=LuraHosting)
- **Deal** · HOSTAFRICA `Linux Cloud C1` — **¥47.71/mo** (R65/mo promo) · [Deal](https://vps0.cc/deals?q=HOSTAFRICA)
- **Deal** · Zenyx `Cloud 4` — **¥34.43/mo** (€3.99/mo promo) · [Deal](https://vps0.cc/deals?q=Zenyx)
- **Deal** · RackNerd `2 GB KVM VPS` — **¥19.96/mo** ($35.99/yr) · [Deal](https://vps0.cc/deals?q=RackNerd)

---

## Providers & Community

- Hosting providers can submit public pricing pages or JSON feeds via [Submit Provider](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=submit-provider.yml) (already integrated via Issues: TovaHub, Zenyx, and 542+ providers).
- Share benchmarks / IP reports: [Benchmark Report](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=benchmark-report.yml) · [Discussions](https://github.com/e-laniakea/awesome-vps-stock/discussions) · [Telegram](https://t.me/+EPmM0bqTmSJkNDk1)

Data synced from [vps0.cc](https://vps0.cc/); always verify final pricing and stock at checkout.
