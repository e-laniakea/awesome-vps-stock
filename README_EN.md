# Awesome VPS Stock

[中文](./README.md) · [vps0.cc](https://vps0.cc/) · [Deals](https://vps0.cc/deals) · [IP Check](https://vps0.cc/ipcheck) · [Reviews](https://vps0.cc/reviews) · [Atom RSS](./feed.xml)

[![Auto Update](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml/badge.svg)](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml)
![Providers](https://img.shields.io/badge/Providers-542-1d4ed8?style=flat-square)
![Plans](https://img.shields.io/badge/Plans-12945-0f766e?style=flat-square)
![In Stock](https://img.shields.io/badge/In%20Stock-9575-15803d?style=flat-square)
![Updated](https://img.shields.io/badge/Updated-2026--12--13%2004%3A26-475569?style=flat-square)

Twice-daily snapshot of verified `in-stock` VPS plans across **542 providers / 12945 plans** (9575 in stock as of `2026-12-13 04:26` UTC), normalized to monthly CNY.

For live filtering, price history, and restock alerts use **[vps0.cc](https://vps0.cc/)** directly. This repo keeps daily diffs, JSON snapshots, and a CLI IP check script.

---

## Daily Movers

> Full log: [docs/daily-movers.md](./docs/daily-movers.md) · RSS: `https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/feed.xml`

- **Restock** · 梦云互联 `新用户年费特惠【2-2】` (Global) — **¥8.25/mo** · [View](https://vps0.cc/#overview?plan=mengyun-1cb74j7)
- **Restock** · TNAHosting `SSD KVM 1GB` (Global) — **¥8.91/mo** · [View](https://vps0.cc/#overview?plan=sheet-tnahosting-ssd-kvm-1gb-2-1-30-yr)
- **Restock** · UQIDC `Platinum 8259CL` (Global) — **¥9.00/mo** · [View](https://vps0.cc/#overview?plan=uqidc-1y45evk)
- **Restock** · ITLDC `GDN HD VDS 100G` (PL · Gdansk) — **¥9.58/mo** · [View](https://vps0.cc/#overview?plan=sheet-itldc-gdn-hd-vds-100g-eu5-gdn-1-0-5-100-mo)
- **Restock** · ITLDC `SOF HD VDS 100G` (BG · Sofia) — **¥9.58/mo** · [View](https://vps0.cc/#overview?plan=sheet-itldc-sof-hd-vds-100g-eu2-sof-1-0-5-100-mo)

---

## Best-Value In-Stock Plans (<= ¥120/mo)

Capped at 2 plans per provider. Full live catalog at [vps0.cc](https://vps0.cc/).

| # | Provider / Plan | Region | Specs | Network / IP | Monthly |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 1 | [ITLDC](https://vps0.cc/providers/itldc) · [GDN HD VDS 100G](https://vps0.cc/#overview?plan=sheet-itldc-gdn-hd-vds-100g-eu5-gdn-1-0-5-100-mo) | PL · Gdansk | 1C 0.5G 100G | 140ms | **¥9.58**/mo (€1.33/mo) |
| 2 | [ITLDC](https://vps0.cc/providers/itldc) · [SKG NVMe VDS 1G](https://vps0.cc/#overview?plan=sheet-itldc-skg-nvme-vds-1g-eu10-skg-1-1-10-mo) | GR · Thessaloniki | 1C 1G 10G | 193ms | **¥28.74**/mo (€3.99/mo) |
| 3 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [德国9929云 \| 2核-2G-1024M](https://vps0.cc/#overview?plan=yanhuoidc-1moeseo) | DE | 2C 2G 60G · 500G | AS9929 · 230ms | **¥30**/mo |
| 4 | [UQIDC](https://vps0.cc/providers/uqidc) · [KC-IPv6-1G](https://vps0.cc/#overview?plan=uqidc-1gnmspz) | US | 1C 1G 10G · 1TB | — | **¥5**/mo |
| 5 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) · [LXC-Ryzen-1](https://vps0.cc/#overview?plan=store-softshellweb-1pnzjfn) | Global | 1C 1G 15G · 1 TB | — | **¥6.65**/mo (from $11.95/yr) |
| 6 | [梦云互联](https://vps0.cc/providers/mengyun) · [新用户年费特惠【2-2】](https://vps0.cc/#overview?plan=mengyun-1cb74j7) | Global | 2C 2G 40G · 不限 | — | **¥8.25**/mo (from ¥99/yr) |
| 7 | [TNAHosting](https://vps0.cc/providers/tnahosting) · [SSD KVM 1GB](https://vps0.cc/#overview?plan=sheet-tnahosting-ssd-kvm-1gb-2-1-30-yr) | Global | 2C 1G 30G · 15 TB | — | **¥8.91**/mo ($16/yr) |
| 8 | [Nuyek](https://vps0.cc/providers/nuyek) · [VPS-1](https://vps0.cc/#overview?plan=sheet-nuyek-vps-1-highland-il-usa-1-1-20-yr) | US · Highland | 1C 1G 20G · 4TB | — | **¥9.99**/mo ($17.95/yr) |
| 9 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) · [LXC - One](https://vps0.cc/#overview?plan=store-softshellweb-jfebw5) | US | 1C 1G 20G · 1500 GB | Ded. IP | **¥9.99**/mo (from $17.95/yr) |
| 10 | [UQIDC](https://vps0.cc/providers/uqidc) · [KC-IPv6-2G](https://vps0.cc/#overview?plan=uqidc-13c2pxc) | US | 1C 2G 30G · 2TB | — | **¥10**/mo |

<details>
<summary>Show #11 – #50 (50 plans total · <a href="./docs/top50.md">Full Page</a>)</summary>

| # | Provider / Plan | Region | Specs | Network / IP | Monthly |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 11 | [Iron Hosting](https://vps0.cc/providers/ironhosting) · [1GB](https://vps0.cc/#overview?plan=store-ironhosting-y2qe5h) | US | 1C 1G 25G · 1.25 TB | Ded. IP | **¥10.55**/mo (from $1.58/mo) |
| 12 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [美国4837 [限时购]](https://vps0.cc/#overview?plan=wenaiyun-1m54l2t) | US | 1C 1G 20G · 200G | AS4837 | **¥13.33**/mo (from ¥160/yr) |
| 13 | [TNAHosting](https://vps0.cc/providers/tnahosting) · [SSD KVM 2GB](https://vps0.cc/#overview?plan=sheet-tnahosting-ssd-kvm-2gb-2-2-50-yr) | Global | 2C 2G 50G · 20 TB | — | **¥13.36**/mo ($24/yr) |
| 14 | [UpNet](https://vps0.cc/providers/upnet) · [VIETNAM SSD 1](https://vps0.cc/#overview?plan=sheet-upnet-vietnam-ssd-1-1-1-20-mo) | VN | 1C 1G 20G · 2 TB | — | **¥13.36**/mo ($2/mo) |
| 15 | [VPSGOD](https://vps0.cc/providers/vpsgod) · [KVM-256MB-YR](https://vps0.cc/#overview?plan=expwh-vpsgod-sku-115) | NL | 2C 0.25G 10G | — | **¥13.91**/mo (from $25/yr) |
| 16 | [CloudCone](https://vps0.cc/providers/cloudcone) · [SSD VPS 1](https://vps0.cc/#overview?plan=cloudcone-ssd-vps-1) | US | 2C 1G 30G · 4 TB | — | **¥14.47**/mo (from $26/yr) |
| 17 | [Webdock](https://vps0.cc/providers/webdock) · [VPS Essential](https://vps0.cc/#overview?plan=webdock-vps-xeon-essential-2025-dk) | DK | 1C 2G 15G · 1 TB | — | **¥15.49**/mo (€2.15/mo) |
| 18 | [KhanWebHost](https://vps0.cc/providers/khanwebhost) · [CA-V4 xmas](https://vps0.cc/#overview?plan=store-khanwebhost-17hvkpl) | CA | 4G 50G · 2 TB | — | **¥20.04**/mo (from $3/mo) |
| 19 | [Infomaniak](https://vps0.cc/providers/infomaniak) · [VPS Lite · 1 vCPU / 2 GB / 20…](https://vps0.cc/#overview?plan=infomaniak-lite-1cpu-2gb-20gb) | CH | 1C 2G 20G · 500 Mbit/s | — | **¥20.9**/mo (CHF 32.4/yr) |
| 20 | [KAGOYA CLOUD VPS](https://vps0.cc/providers/kagoya) · [NVMe 1GB](https://vps0.cc/#overview?plan=kagoya-nvme-1gb) | JP | 1C 1G 100G | — | **¥20.94**/mo (JP¥6072/yr) |
| 21 | [FreakHosting](https://vps0.cc/providers/freakhosting) · [BVPS-2](https://vps0.cc/#overview?plan=sheet-freakhosting-bvps-2-frankfurt-2-2-50-mo) | DE · Frankfurt | 2C 2G 50G · 10Gbps | — | **¥21.54**/mo (€2.99/mo) |
| 22 | [Cherry Servers](https://vps0.cc/providers/cherryservers) · [Cloud VPS 1 (Gen 2)](https://vps0.cc/#overview?plan=social-cherryservers-899-5) | SE · Stockholm | 1C 1G 20G · 1TB | — | **¥21.61**/mo (from €3/mo) |
| 23 | [宝乐云](https://vps0.cc/providers/baoleyun) · [新加坡金牌云—2核2G](https://vps0.cc/#overview?plan=baoleyun-18di56u) | SG | 2C 2G | — | **¥22**/mo |
| 24 | [梦云互联](https://vps0.cc/providers/mengyun) · [国庆年费特惠【8-8】](https://vps0.cc/#overview?plan=mengyun-1e9dhm5) | Global | 8C 8G 80G · 不限 | — | **¥27.75**/mo (from ¥333/yr) |
| 25 | [KAGOYA CLOUD VPS](https://vps0.cc/providers/kagoya) · [NVMe 2GB](https://vps0.cc/#overview?plan=kagoya-nvme-2gb) | JP | 2C 2G 200G | — | **¥29.6**/mo (JP¥8580/yr) |
| 26 | [融兴云机](https://vps0.cc/providers/kvidc) · [马来西亚BGP 2H2G](https://vps0.cc/#overview?plan=kvidc-pw3y9m) | MY | 2C 2G 60G · 10Mbps | BGP | **¥30**/mo |
| 27 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [香港CN2 GIA 弹性 [大宽带] 2区](https://vps0.cc/#overview?plan=wenaiyun-dwozge) | HK | 1C 1G 20G · 10-20M | CN2 GIA · CN2 | **¥30**/mo |
| 28 | [FreakHosting](https://vps0.cc/providers/freakhosting) · [BVPS-3](https://vps0.cc/#overview?plan=sheet-freakhosting-bvps-3-frankfurt-3-4-100-mo) | DE · Frankfurt | 3C 4G 100G · 10Gbps | — | **¥32.35**/mo (€4.49/mo) |
| 29 | [Vultr](https://vps0.cc/providers/vultr) · [vc2-1c-1gb](https://vps0.cc/#overview?plan=vultr-mad-vc2-1c-1gb) | ES · Madrid | 1C 1G 25G · 1024 GB | — | **¥33.39**/mo ($5/mo) |
| 30 | [OVHcloud](https://vps0.cc/providers/ovhcloud) · [VPS-1 2027](https://vps0.cc/#overview?plan=ovhcloud-sgp-vps-2027-model1) | SG | 2C 4G 40G · 500 Mbps | — | **¥33.91**/mo (CA$7.3/mo) |
| 31 | [不二云](https://vps0.cc/providers/cb2) · [ECS·日本精品.大带宽](https://vps0.cc/#overview?plan=cb2-1r5np74) | JP | 1C 1G 500G · 500G | — | **¥35**/mo |
| 32 | [DediOne](https://vps0.cc/providers/dedione) · [20260520-LAX.VPS.CN.2C2G40G-S…](https://vps0.cc/#overview?plan=store-dedione-1g705go) | US | 2G 40G · 200Mbps | 146ms | **¥14.47**/mo ($25.99/yr) |
| 33 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [美国轻量云 \| 2核-2G-20M](https://vps0.cc/#overview?plan=yanhuoidc-1s23a0i) | US | 2C 2G 40G · 20M | 143ms | **¥16**/mo |
| 34 | [DediOne](https://vps0.cc/providers/dedione) · [LAX.VPS.CMIN2.1C1G10G-Annual](https://vps0.cc/#overview?plan=store-dedione-uxbi6z) | US | 1G 10G · 500GB | CMIN2 · 145ms | **¥16.69**/mo ($29.99/yr) |
| 35 | [HostSailor](https://vps0.cc/providers/hostsailor) · [Mini sailor](https://vps0.cc/#overview?plan=hostsailor-kvm-vps-ssd-mini-sailor) | US | 1C 0.25G 10G · 256GB | 142ms | **¥19.97**/mo ($2.99/mo) |
| 36 | [桔子数据](https://vps0.cc/providers/95vps) · [香港优化CN2云-A型](https://vps0.cc/#overview?plan=95vps-j666xm) | HK | 2C 2G 30G · 10Mbps | CN2 · 4ms | **¥30**/mo |
| 37 | [ExtraVM](https://vps0.cc/providers/extravm) · [1GB RAM](https://vps0.cc/#overview?plan=store-extravm-18nmnur) | SG | 1C 1G 15G · 1TB | 31ms | **¥33.39**/mo ($5/mo) |
| 38 | [BackWaves](https://vps0.cc/providers/backwaves) · [TKY \| BGP \| IIJ 01](https://vps0.cc/#overview?plan=expwh-backwaves-sku-7) | JP | 2C 2G 15G · 1000 Mbps | IIJ · BGP · 50ms | **¥34.03**/mo (from HK$39.9/mo) |
| 39 | [VirMach](https://vps0.cc/providers/virmach) · [Value+ LITE](https://vps0.cc/#overview?plan=sheet-virmach-value-lite-1-0-5-10-yr) | Global | 1C 0.5G 10G | — | **¥6.68**/mo ($12/yr) |
| 40 | [Innova Communicat…](https://vps0.cc/providers/innovacommunications) · [1GB-1C](https://vps0.cc/#overview?plan=store-innovacommunications-66ok0r) | Global | 1C 1G 10G · 150mbps | — | **¥8.63**/mo (£1/mo) |
| 41 | [Hostodo](https://vps0.cc/providers/hostodo) · [EPYC-1G1C16GN](https://vps0.cc/#overview?plan=sheet-hostodo-epyc-1g1c16gn-1-1-20-yr) | Global | 1C 1G 20G · 3072GB | — | **¥11.13**/mo ($20/yr) |
| 42 | [HostFactor](https://vps0.cc/providers/hostfactor) · [NVMe SSD 10 GB](https://vps0.cc/#overview?plan=sheet-hostfactor-nvme-ssd-10-gb-1-1-10-mo) | Global | 1C 1G 10G · 1 TB | — | **¥11.96**/mo (€1.66/mo) |
| 43 | [OrangeVPS](https://vps0.cc/providers/orangevps) · [BF26-1](https://vps0.cc/#overview?plan=store-orangevps-klvsk3) | Global | 1C 2G 20G · 1 TB | — | **¥12.16**/mo (from $1.82/mo) |
| 44 | [Caliber Node](https://vps0.cc/providers/calibernode) · [VPS 1](https://vps0.cc/#overview?plan=sheet-calibernode-vps-1-1-1-10-qtr) | Global | 1C 1G 10G · 1 TB | — | **¥12.69**/mo ($5.7/qtr) |
| 45 | [MHYIDC](https://vps0.cc/providers/mhyidc) · [TW-HKG - 512M](https://vps0.cc/#overview?plan=store-mhyidc-14t7xvz) | HK | 1C 0.5G 10G | Native IP | **¥12.99**/mo |
| 46 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HKLR-Zero](https://vps0.cc/#overview?plan=store-lamhosting-pqq8tv) | HK | 1C 0.5G 10G · 512G 1-way | — | **¥12.99**/mo |
| 47 | [HostNamaste](https://vps0.cc/providers/hostnamaste) · [OpenVZ-256](https://vps0.cc/#overview?plan=expwh-hostnamaste-sku-42) | Global | 1C 0.25G 10G · 256 GB | — | **¥13.36**/mo (from $24/yr) |
| 48 | [NoSLA Cloud](https://vps0.cc/providers/noslacloud) · [洛杉矶-26冬-小杯](https://vps0.cc/#overview?plan=noslacloud-x267c7) | US | 1C 0.75G 7G · 300 GB | — | **¥14.92**/mo (¥179/yr) |
| 49 | [Bumboohost](https://vps0.cc/providers/bumboohost) · [BUMBOO#1-1](https://vps0.cc/#overview?plan=store-bumboohost-vqpogp) | Global | 1C 1G 20G · 200Mbps | — | **¥15.35**/mo (VND 60000/mo) |
| 50 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HiNet-A](https://vps0.cc/#overview?plan=lamhosting-hinet-a) | TW | 1C 1G 20G · 1T 1-way | HiNet · Dynamic IP | **¥15.99**/mo |

</details>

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
| 3 | [MikuNetwork](https://vps0.cc/providers/mikunetwork) · [HKG Pro Special](https://vps0.cc/#overview?plan=expwh-mikunetwork-sku-42) | HK | 1C 0.5G 5G · 1Gbps | NAT · Native IP | **¥17.06**/mo (HK$60/qtr) |
| 4 | [丽萨主机](https://vps0.cc/providers/lisahost) · [美国9929精品网 - 美国原生ip](https://vps0.cc/#overview?plan=lisahost-66) | US | 1C 1G 10G · 400GB | AS9929 · Native IP | **¥24.92**/mo (¥299/yr) |
| 5 | [MHYIDC](https://vps0.cc/providers/mhyidc) · [TW-HKG - 1024M](https://vps0.cc/#overview?plan=store-mhyidc-vtmmox) | HK | 2C 1G 20G | Native IP | **¥25.99**/mo |
| 6 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HiNet-B](https://vps0.cc/#overview?plan=lamhosting-hinet-b) | TW | 2C 2G 20G · 2T 1-way | HiNet · Dynamic IP | **¥29.99**/mo |
| 7 | [桔子数据](https://vps0.cc/providers/95vps) · [德国双ISP住宅云主机◆2核 2GB A型](https://vps0.cc/#overview?plan=95vps-8xjyty) | DE | 2C 2G 40G · 不限 | Residential · Dual-ISP | **¥30**/mo |
| 8 | [丽萨主机](https://vps0.cc/providers/lisahost) · [美国4837三网大陆回程优化 - 双ISP家宽住宅美国原生…](https://vps0.cc/#overview?plan=lisahost-52) | US | 1C 1G 10G · 600GB | AS4837 · CN Opt | **¥33.25**/mo (¥399/yr) |
| 9 | [丽萨主机](https://vps0.cc/providers/lisahost) · [【特价年付】美国芝加哥双isp家宽住宅原生VPS - 特价…](https://vps0.cc/#overview?plan=lisahost-176) | US | 1C 1G 10G · 600GB | Residential · Dual-ISP | **¥33.25**/mo (¥399/yr) |
| 10 | [丽萨主机](https://vps0.cc/providers/lisahost) · [美国纽约双isp家宽住宅原生VPS - 特价年付版](https://vps0.cc/#overview?plan=lisahost-155) | US | 1C 1G 10G · 600GB | Residential · Dual-ISP | **¥33.25**/mo (¥399/yr) |

</details>

---

## CLI IP Purity Check

Run on any Linux server to check IP risk score, native/broadcast status, RBL hits, and AI region availability (web version with 5-node ping: [vps0.cc/ipcheck](https://vps0.cc/ipcheck)):

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/scripts/vps0-ip-check.sh)
```

Supports `[ip|domain|asn]`, `--md`, and `--json`.

---

## Forkable Stock Watcher

Fork this repo, uncomment `schedule` in [`.github/workflows/watch-my-vps.yml`](./.github/workflows/watch-my-vps.yml), set `WATCH_REGION` / `WATCH_MAX_CNY` / `WATCH_QUERY` variables, and add `WEBHOOK_URL` (or `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID`) secret.

---

## Links

- Data: [`data/snapshot.json`](./data/snapshot.json) · RSS: [`feed.xml`](./feed.xml)
- [Submit Missing Provider](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=submit-provider.yml) · [Benchmark Report](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=benchmark-report.yml) · [Discussions](https://github.com/e-laniakea/awesome-vps-stock/discussions) · [Telegram](https://t.me/+EPmM0bqTmSJkNDk1)
