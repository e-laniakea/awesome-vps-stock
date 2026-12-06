# Awesome VPS Stock

[中文](./README.md) · [Live Dashboard](https://vps0.cc/) · [Deals](https://vps0.cc/deals) · [IP Check](https://vps0.cc/ipcheck) · [Route Reviews](https://vps0.cc/reviews) · [Atom RSS](./feed.xml)

[![Auto Update](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml/badge.svg)](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml)
![Providers](https://img.shields.io/badge/Providers-144-1d4ed8?style=flat-square)
![Plans](https://img.shields.io/badge/Plans-8460-0f766e?style=flat-square)
![In Stock](https://img.shields.io/badge/In%20Stock-5505-15803d?style=flat-square)
![Updated](https://img.shields.io/badge/Updated-2026--12--06%2004%3A49-475569?style=flat-square)

Twice-daily snapshot of verified `in-stock` VPS plans across **144 providers (8460 plans)** from [VPS0.cc](https://vps0.cc/), normalized to equivalent monthly CNY (`annual / 12`, `hourly * 730`).

- **Last Updated**: `2026-12-06 04:49` (UTC)
- **Currently In Stock**: `5505` plans
- **Use [VPS0.cc](https://vps0.cc/)** for minute-by-minute live polling, interactive filters, price history, and browser/Telegram alerts. Use this repo for daily diffs, RSS feeds, [`data/snapshot.json`](./data/snapshot.json), CLI diagnostics, and forkable GitHub Actions watchers.

---

## Daily Movers (Restocks / Price Drops / Deals)

> Full log: [docs/daily-movers.md](./docs/daily-movers.md) · Atom Feed: `https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/feed.xml`

- **[Restocked]** SoftShellWeb `LXC - IPv6 Only` (🇺🇸 United States) — **¥5.53/mo** · [Inspect](https://vps0.cc/#overview?plan=store-softshellweb-ulcsqy)
- **[Restocked]** SoftShellWeb `LXC - Two IPv6 Only` (🇺🇸 United States) — **¥8.86/mo** · [Inspect](https://vps0.cc/#overview?plan=store-softshellweb-q6p4j4)
- **[Restocked]** SoftShellWeb `LXC-Ryzen-2` (Global) — **¥12.19/mo** · [Inspect](https://vps0.cc/#overview?plan=store-softshellweb-1pxz54m)
- **[Restocked]** SoftShellWeb `LXC - Two` (🇺🇸 United States) — **¥13.86/mo** · [Inspect](https://vps0.cc/#overview?plan=store-softshellweb-h3kg9r)
- **[Restocked]** DediOne `20260616-KC.VPS.CN.2C2G50G-Special-25.99` (🇺🇸 United States) — **¥14.43/mo** · [Inspect](https://vps0.cc/#overview?plan=store-dedione-1kd4iez)
- **[Restocked]** DediOne `20260520-LAX.VPS.CN.2C2G40G-Special-25.99` (🇺🇸 United States) — **¥14.43/mo** · [Inspect](https://vps0.cc/#overview?plan=store-dedione-1g705go)
- **[Restocked]** Bumboohost `BUMBOO#1-1` (Global) — **¥15.31/mo** · [Inspect](https://vps0.cc/#overview?plan=store-bumboohost-vqpogp)
- **[Restocked]** Vultr `vc2-1c-0.5gb-v6` (🇺🇸 United States) — **¥16.66/mo** · [Inspect](https://vps0.cc/#overview?plan=vultr-atl-vc2-1c-0.5gb-v6)

---

## Top 50 Best-Value In-Stock Plans (<= ¥120/mo)

> Filtered to verified `in-stock` mainstream plans (`<= ¥120/mo` equivalent), capped at 2 plans per provider.

| # | Provider | Plan | Location | Specs | Network / IP | Price | Equiv. Monthly | Action |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | ---: | :---: |
| 1 | [DediOne](https://vps0.cc/providers/dedione) | 20250927-KC-Special-20.99 | 🇺🇸 United States | 2GB / 40GB · 4TB | BGP / Standard (175ms) | $20.99/yr | **¥11.66**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-dedione-1t0dfig) |
| 2 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) | LXC-Ryzen-1 | Global | 1C / 1GB / 15GB · 1 TB | BGP / Standard | from $11.95/yr | **¥6.64**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-softshellweb-1pnzjfn) |
| 3 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) | LXC - One | 🇺🇸 United States | 1C / 1GB / 20GB · 1500 GB | Dedicated IP | from $17.95/yr | **¥9.97**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-softshellweb-jfebw5) |
| 4 | [Iron Hosting](https://vps0.cc/providers/ironhosting) | 1GB | 🇺🇸 United States | 1C / 1GB / 25GB · 1.25 TB | Dedicated IP | from $1.58/mo | **¥10.53**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-ironhosting-y2qe5h) |
| 5 | [CloudCone](https://vps0.cc/providers/cloudcone) | SSD VPS 1 | 🇺🇸 United States | 2C / 1GB / 30GB · 4 TB | BGP / Standard | from $26/yr | **¥14.44**/mo | [Live Stock](https://vps0.cc/#overview?plan=cloudcone-ssd-vps-1) |
| 6 | [Webdock](https://vps0.cc/providers/webdock) | VPS Essential | 🇩🇰 Denmark | 1C / 2GB / 15GB · 1 TB Outgoing Transfer Limit | BGP / Standard | €2.15/mo | **¥15.51**/mo | [Live Stock](https://vps0.cc/#overview?plan=webdock-vps-xeon-essential-2025-dk) |
| 7 | [KhanWebHost](https://vps0.cc/providers/khanwebhost) | CA-V4 xmas | 🇨🇦 Canada | 4GB / 50GB · 2 TB | BGP / Standard | from $3/mo | **¥19.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-khanwebhost-17hvkpl) |
| 8 | [Infomaniak](https://vps0.cc/providers/infomaniak) | VPS Lite · 1 vCPU / 2 GB / 20 GB | 🇨🇭 Switzerland | 1C / 2GB / 20GB · 500 Mbit/s | BGP / Standard | CHF 32.4/yr | **¥21.12**/mo | [Live Stock](https://vps0.cc/#overview?plan=infomaniak-lite-1cpu-2gb-20gb) |
| 9 | [Cherry Servers](https://vps0.cc/providers/cherryservers) | Cloud VPS 1 (Gen 2) | 🇱🇹 Lithuania | 1C / 1GB / 20GB · 1TB | BGP / Standard | from €3/mo | **¥21.65**/mo | [Live Stock](https://vps0.cc/#overview?plan=social-cherryservers-899-1) |
| 10 | [轻云互联](https://vps0.cc/providers/qingyunl) | 美国·晓 | 🇺🇸 United States | 0.5GB / 40GB · Unlimited | CN2 GIA, CN2 | ¥22/mo | **¥22.00**/mo | [Live Stock](https://vps0.cc/#overview?plan=qingyunl-sku-209) |
| 11 | [CloudCone](https://vps0.cc/providers/cloudcone) | SSD VPS 2 | 🇺🇸 United States | 4C / 2GB / 60GB · 7 TB | BGP / Standard | from $44/yr | **¥24.44**/mo | [Live Stock](https://vps0.cc/#overview?plan=cloudcone-ssd-vps-2) |
| 12 | [HOSTAFRICA](https://vps0.cc/providers/hostafrica) | Linux Cloud C1 | 🇿🇦 South Africa | 1C / 1GB / 20GB · Unlimited | BGP / Standard | R65/mo | **¥24.87**/mo | [Live Stock](https://vps0.cc/#overview?plan=hostafrica-south-africa-c1) |
| 13 | [轻云互联](https://vps0.cc/providers/qingyunl) | QiSuper-建站型(香港) | 🇭🇰 Hong Kong | 2C / 1GB / 60GB · Unlimited | CN2 GIA, CN2 | ¥30/mo | **¥30.00**/mo | [Live Stock](https://vps0.cc/#overview?plan=qingyunl-sku-195) |
| 14 | [Contabo](https://vps0.cc/providers/contabo) | Cloud VPS 4 | Global | 4C / 8GB / 100GB · Unlimited Traffic* | BGP / Standard | from €105.6/2yr | **¥31.75**/mo | [Live Stock](https://vps0.cc/#overview?plan=contabo-cloud-vps-4) |
| 15 | [Vultr](https://vps0.cc/providers/vultr) | vc2-1c-1gb | 🇪🇸 Spain | 1C / 1GB / 25GB · 1024 GB | BGP / Standard | $5/mo | **¥33.32**/mo | [Live Stock](https://vps0.cc/#overview?plan=vultr-mad-vc2-1c-1gb) |
| 16 | [DediOne](https://vps0.cc/providers/dedione) | 20260606-LAX.VPS.CMIN2.1C1G10G-Special-19.99 | 🇺🇸 United States | 1GB / 10GB · 5Mbps | CMIN2 (156ms) | $19.99/yr | **¥11.10**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-dedione-ob3iwh) |
| 17 | [HostSailor](https://vps0.cc/providers/hostsailor) | Mini sailor | 🇺🇸 United States | 1C / 0.25GB / 10GB · 256GB | BGP / Standard (142ms) | $2.99/mo | **¥19.93**/mo | [Live Stock](https://vps0.cc/#overview?plan=hostsailor-kvm-vps-ssd-mini-sailor) |
| 18 | [Vultr](https://vps0.cc/providers/vultr) | vc2-1c-0.5gb | 🇺🇸 United States | 1C / 0.5GB / 10GB · 512 GB | BGP / Standard (299ms) | $3.5/mo | **¥23.33**/mo | [Live Stock](https://vps0.cc/#overview?plan=vultr-ewr-vc2-1c-0.5gb) |
| 19 | [HostSailor](https://vps0.cc/providers/hostsailor) | Sailor | 🇺🇸 United States | 2C / 0.5GB / 15GB · 512GB | BGP / Standard (142ms) | $4.99/mo | **¥33.26**/mo | [Live Stock](https://vps0.cc/#overview?plan=hostsailor-kvm-vps-ssd-sailor) |
| 20 | [ExtraVM](https://vps0.cc/providers/extravm) | 1GB RAM | 🇯🇵 Japan | 1C / 1GB / 15GB · 1TB | BGP / Standard (44ms) | $5/mo | **¥33.32**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-extravm-1vh2rta) |
| 21 | [Innova Communications](https://vps0.cc/providers/innovacommunications) | 1GB-1C | Global | 1C / 1GB / 10GB · 150mbps | BGP / Standard | £1/mo | **¥8.66**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-innovacommunications-66ok0r) |
| 22 | [MHYIDC](https://vps0.cc/providers/mhyidc) | TW-HKG - 512M | 🇭🇰 Hong Kong | 1C / 0.5GB / 10GB | Native IP | from ¥12.99/mo | **¥12.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-mhyidc-14t7xvz) |
| 23 | [Lamhosting](https://vps0.cc/providers/lamhosting) | HKLR-Zero | 🇭🇰 Hong Kong | 1C / 0.5GB / 10GB · 512G 1-way | BGP / Standard | from ¥12.99/mo | **¥12.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-lamhosting-pqq8tv) |
| 24 | [Bumboohost](https://vps0.cc/providers/bumboohost) | BUMBOO#1-1 | Global | 1C / 1GB / 20GB · 200Mbps | BGP / Standard | VND 60000/mo | **¥15.31**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-bumboohost-vqpogp) |
| 25 | [Cloudzy](https://vps0.cc/providers/cloudzy) | Cloud VPS · 512 MB | Global | 1C / 0.5GB / 20GB · 1 TB | BGP / Standard | $2.48/mo | **¥16.53**/mo | [Live Stock](https://vps0.cc/#overview?plan=cloudzy-cloud-vps-512mb) |
| 26 | [Iron Hosting](https://vps0.cc/providers/ironhosting) | 2GB | 🇺🇸 United States | 1C / 2GB / 30GB · 2 TB | Dedicated IP | from $2.58/mo | **¥17.19**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-ironhosting-1sqvrqg) |
| 27 | [Innova Communications](https://vps0.cc/providers/innovacommunications) | 2GB-2C | Global | 2C / 2GB / 20GB · 250mbps | BGP / Standard | £2/mo | **¥17.32**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-innovacommunications-1oj0lea) |
| 28 | [Ciallo Networks](https://vps0.cc/providers/ciallonetworks) | Lite | 🇩🇪 Germany | 1C / 0.5GB / 4GB · 500 GB | BGP / Standard | ¥19.9/mo | **¥19.90**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-ciallonetworks-git4l7) |
| 29 | [Lamhosting](https://vps0.cc/providers/lamhosting) | HKCR-A | 🇭🇰 Hong Kong | 1C / 1GB / 20GB · 512G 1-way | BGP / Standard | from ¥19.99/mo | **¥19.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-lamhosting-w3fth6) |
| 30 | [MHYIDC](https://vps0.cc/providers/mhyidc) | HK BGP - 512M | 🇭🇰 Hong Kong | 1C / 0.5GB / 20GB | BGP | from ¥19.99/mo | **¥19.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-mhyidc-1ke0n1i) |
| 31 | [TotHost](https://vps0.cc/providers/tothost) | TOT K Lite | Global | 1C / 0.5GB / 8GB · Unlimited TRAFFIC | BGP / Standard | from $3/mo | **¥19.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-tothost-15rkx1f) |
| 32 | [Bumboohost](https://vps0.cc/providers/bumboohost) | BUMBOO#1-2 | Global | 1C / 2GB / 25GB · 200Mbps | BGP / Standard | VND 80000/mo | **¥20.41**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-bumboohost-uwqvds) |
| 33 | [Cloudzy](https://vps0.cc/providers/cloudzy) | Cloud VPS · 1 GB | Global | 1C / 1GB / 25GB · 1 TB | BGP / Standard | $3.48/mo | **¥23.19**/mo | [Live Stock](https://vps0.cc/#overview?plan=cloudzy-cloud-vps-1gb) |
| 34 | [TotHost](https://vps0.cc/providers/tothost) | TOT K11 | Global | 1C / 1GB / 20GB · Unlimited TRAFFIC | BGP / Standard | from $3.56/mo | **¥23.73**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-tothost-1v4lap2) |
| 35 | [Ciallo Networks](https://vps0.cc/providers/ciallonetworks) | Lite | 🇭🇰 Hong Kong | 1C / 2GB / 20GB · 1 TB | BGP / Standard | ¥23.9/mo | **¥23.90**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-ciallonetworks-krukd9) |
| 36 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 美国9929精品网 - 美国原生ip | 🇺🇸 United States | 1C / 1GB / 10GB · 400GB | AS9929, Native IP | ¥299/yr | **¥24.92**/mo | [Live Stock](https://vps0.cc/#overview?plan=lisahost-66) |
| 37 | [Servarica](https://vps0.cc/providers/servarica) | V2 Shared SLIM Slice 2 | 🇨🇦 Canada | 2C / 2GB / 60GB · 250mbps | BGP / Standard | $4/mo | **¥26.66**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-servarica-sku-698) |
| 38 | [Contabo](https://vps0.cc/providers/contabo) | Storage VPS 10 | Global | 2C / 4GB / 300GB · Unlimited Traffic* | BGP / Standard | from €105.6/2yr | **¥31.75**/mo | [Live Stock](https://vps0.cc/#overview?plan=contabo-storage-vps-10) |
| 39 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 美国4837三网大陆回程优化 - 双ISP家宽住宅美国原生IP | 🇺🇸 United States | 1C / 1GB / 10GB · 600GB | AS4837, 大陆优化, Native IP | ¥399/yr | **¥33.25**/mo | [Live Stock](https://vps0.cc/#overview?plan=lisahost-52) |
| 40 | [Akamai Cloud (Linode)](https://vps0.cc/providers/linode) | Nanode 1GB | 🇪🇸 Spain | 1C / 1GB / 25GB · 1000 GB Outbound | BGP / Standard | $5/mo | **¥33.32**/mo | [Live Stock](https://vps0.cc/#overview?plan=linode-es-mad-g6-nanode-1) |
| 41 | [Tudcloud](https://vps0.cc/providers/tudcloud) | HK.KVM.1C1G | 🇭🇰 Hong Kong | 1C / 1GB / 10GB · 3Mbps | CN2 GIA, CN2 | from $5/mo | **¥33.32**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-tudcloud-68rjac) |
| 42 | [Servarica](https://vps0.cc/providers/servarica) | V2 Shared SLIM Slice 4 | 🇨🇦 Canada | 4C / 4GB / 120GB · 250mbps | BGP / Standard | $6/mo | **¥39.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-servarica-sku-699) |
| 43 | [Akamai Cloud (Linode)](https://vps0.cc/providers/linode) | Nanode 1GB | 🇮🇩 Indonesia | 1C / 1GB / 25GB · 1000 GB Outbound | BGP / Standard | $6/mo | **¥39.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=linode-id-cgk-g6-nanode-1) |
| 44 | [AkkoCloud](https://vps0.cc/providers/akkocloud) | 英国伦敦KVM-CN2-A2 mini 年付特惠套餐 | 🇬🇧 UK | 1C / 1GB / 15GB · 1000Mbps | CN2 | ¥499/yr | **¥41.58**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-akkocloud-sku-153) |
| 45 | [Tamago Network](https://vps0.cc/providers/tamagonetwork) | HKBN.NAT.2500M.VPS.7 | Global | 1C / 1GB / 10GB · 5000 GB | HKBN, Dynamic IP, Dedicated IP | from $10/mo | **¥66.65**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-tamagonetwork-k2yc55) |
| 46 | [Host Addon](https://vps0.cc/providers/hostaddon) | HAMK - VPS 2 | 🇲🇰 North Macedonia | 2C / 2GB / 40GB · 10 Gbit | BGP / Standard | from $11.99/mo | **¥79.91**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-hostaddon-1wnta6a) |
| 47 | [Misaka Network](https://vps0.cc/providers/misaka) | S2N-1C1G | 🇺🇸 United States | 1C / 1GB / 16GB · 1 TB Higher direction | BGP / Standard (158ms) | $6/mo | **¥39.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=misaka-sanjose-s2n-1c1g-premium) |
| 48 | [Misaka Network](https://vps0.cc/providers/misaka) | S2N-1C2G | 🇺🇸 United States | 1C / 2GB / 32GB · 2 TB Higher direction | BGP / Standard (125ms) | $10/mo | **¥66.65**/mo | [Live Stock](https://vps0.cc/#overview?plan=misaka-seattle-s2n-1c2g-premium) |
| 49 | [OrangeVPS](https://vps0.cc/providers/orangevps) | BASIC-US-2 | 🇺🇸 United States | 2C / 4GB / 40GB · 4 TB | BGP / Standard | from $6/mo | **¥39.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-orangevps-wighv0) |
| 50 | [HOSTAFRICA](https://vps0.cc/providers/hostafrica) | Linux Cloud C2 | 🇿🇦 South Africa | 1C / 2GB / 50GB · Unlimited | BGP / Standard | R107.5/mo | **¥41.13**/mo | [Live Stock](https://vps0.cc/#overview?plan=hostafrica-south-africa-c2) |

---

## Curated Lists

- **China-Optimized Routes (CN2 GIA / AS9929 / CMIN2 / HiNet)**: [docs/cn-optimized.md](./docs/cn-optimized.md) · [Live](https://vps0.cc/vps/cn2-gia)
- **Native / Residential IP**: [docs/native-ip.md](./docs/native-ip.md) · [Live](https://vps0.cc/vps/native-ip)
- **Budget Picks (<= ¥35 / ~$5/mo)**: [docs/budget-vps.md](./docs/budget-vps.md) · [Live Deals](https://vps0.cc/deals)
- **Regional Picks (JP / HK / US / SG)**: [docs/regions.md](./docs/regions.md)

### Native / Residential IP Top 10 Preview

| # | Provider | Plan | Location | Specs | Network / IP | Price | Equiv. Monthly | Action |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | ---: | :---: |
| 1 | [MHYIDC](https://vps0.cc/providers/mhyidc) | TW-HKG - 512M | 🇭🇰 Hong Kong | 1C / 0.5GB / 10GB | Native IP | from ¥12.99/mo | **¥12.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-mhyidc-14t7xvz) |
| 2 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 美国9929精品网 - 美国原生ip | 🇺🇸 United States | 1C / 1GB / 10GB · 400GB | AS9929, Native IP | ¥299/yr | **¥24.92**/mo | [Live Stock](https://vps0.cc/#overview?plan=lisahost-66) |
| 3 | [MHYIDC](https://vps0.cc/providers/mhyidc) | TW-HKG - 1024M | 🇭🇰 Hong Kong | 2C / 1GB / 20GB | Native IP | from ¥25.99/mo | **¥25.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=store-mhyidc-vtmmox) |
| 4 | [Lamhosting](https://vps0.cc/providers/lamhosting) | HiNet-B | 🇹🇼 Taiwan | 2C / 2GB / 20GB · 2T 1-way | HiNet, Dynamic IP, Shared IP | from ¥29.99/mo | **¥29.99**/mo | [Live Stock](https://vps0.cc/#overview?plan=lamhosting-hinet-b) |
| 5 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 美国4837三网大陆回程优化 - 双ISP家宽住宅美国原生IP | 🇺🇸 United States | 1C / 1GB / 10GB · 600GB | AS4837, 大陆优化, Native IP | ¥399/yr | **¥33.25**/mo | [Live Stock](https://vps0.cc/#overview?plan=lisahost-52) |
| 6 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 【特价年付】美国芝加哥双isp家宽住宅原生VPS - 特价年付版 | 🇺🇸 United States | 1C / 1GB / 10GB · 600GB | 住宅 / 家宽, Dual-ISP, ISP IP | ¥399/yr | **¥33.25**/mo | [Live Stock](https://vps0.cc/#overview?plan=lisahost-176) |
| 7 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 美国纽约双isp家宽住宅原生VPS - 特价年付版 | 🇺🇸 United States | 1C / 1GB / 10GB · 600GB | 住宅 / 家宽, Dual-ISP, ISP IP | ¥399/yr | **¥33.25**/mo | [Live Stock](https://vps0.cc/#overview?plan=lisahost-155) |
| 8 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 美国芝加哥双isp家宽住宅原生VPS - 特价年付版 | 🇺🇸 United States | 1C / 1GB / 10GB · 600GB | 住宅 / 家宽, Dual-ISP, ISP IP | ¥399/yr | **¥33.25**/mo | [Live Stock](https://vps0.cc/#overview?plan=lisahost-161) |
| 9 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 【特价年付】美国纽约双isp家宽住宅原生VPS - 特价年付版 | 🇺🇸 United States | 1C / 1GB / 10GB · 600GB | 住宅 / 家宽, Dual-ISP, ISP IP | ¥399/yr | **¥33.25**/mo | [Live Stock](https://vps0.cc/#overview?plan=lisahost-170) |
| 10 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 英国双ISP住宅IP VPS - 特价年付版 | 🇬🇧 UK | 1C / 1GB / 10GB · 2000GB | BGP, 住宅 / 家宽, Dual-ISP | ¥466/yr | **¥38.83**/mo | [Live Stock](https://vps0.cc/#overview?plan=lisahost-103) |

---

## One-Line CLI IP Purity Check

Run directly over SSH on any Linux VPS (checks IP risk score, native/broadcast status, RBL hits, Claude/OpenAI region):

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/scripts/vps0-ip-check.sh)
```

Supports `[ip|domain|asn]`, `--md`, and `--json`. Visual card & 5-region live ping: [vps0.cc/ipcheck](https://vps0.cc/ipcheck).

---

## Forkable Stock Watcher (Free GitHub Actions)

Fork this repo, uncomment `schedule` in [`.github/workflows/watch-my-vps.yml`](./.github/workflows/watch-my-vps.yml), set `WATCH_REGION` / `WATCH_MAX_CNY` / `WATCH_QUERY` repository variables, and optionally set `WEBHOOK_URL` or `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID` secrets.

---

## Contribute

- [Submit Missing Provider](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=submit-provider.yml)
- [Submit Benchmark / IP Report](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=benchmark-report.yml)
- [Discussions](https://github.com/e-laniakea/awesome-vps-stock/discussions) · [Telegram Community](https://t.me/+EPmM0bqTmSJkNDk1)
