# Awesome VPS Stock

[English](./README_EN.md) · [实时看板](https://vps0.cc/) · [捡漏区](https://vps0.cc/deals) · [IP 查询](https://vps0.cc/ipcheck) · [线路测评](https://vps0.cc/reviews) · [技术教程](https://vps0.cc/guides) · [Atom RSS](./feed.xml)

[![Auto Update](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml/badge.svg)](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml)
![Providers](https://img.shields.io/badge/Providers-144-1d4ed8?style=flat-square)
![Plans](https://img.shields.io/badge/Plans-8460-0f766e?style=flat-square)
![In Stock](https://img.shields.io/badge/In%20Stock-5505-15803d?style=flat-square)
![Updated](https://img.shields.io/badge/Updated-2026--12--06%2012%3A49-475569?style=flat-square)

每 12 小时从 [VPS0.cc](https://vps0.cc/) 同步全球 **144 家厂商、8460 款官方套餐** 的在售状态与汇率，按等效人民币月付（年付 ÷ 12、小时 × 730）整理有货榜单、异动记录与 IP 检测脚本。

- **最后更新**：`2026-12-06 12:49`（UTC+8）
- **当前全站有货**：`5505` 款
- **主站与本仓库分工**：主站 [VPS0.cc](https://vps0.cc/) 提供分钟级轮询筛选、价格曲线、实测延迟与浏览器补货通知；本仓库提供定时归档、异动 Diff、`data/snapshot.json`、[Atom 订阅](./feed.xml) 与终端脚本。

---

## 今日异动（补货 / 降价 / 官网特惠）

> 完整异动与当前特惠列表：[docs/daily-movers.md](./docs/daily-movers.md) ｜ RSS 订阅地址：`https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/feed.xml`

- **[新补货]** SoftShellWeb `LXC - IPv6 Only`（🇺🇸 美国·洛杉矶）— **¥5.53/月** · [核验库存](https://vps0.cc/#overview?plan=store-softshellweb-ulcsqy)
- **[新补货]** SoftShellWeb `LXC - Two IPv6 Only`（🇺🇸 美国·洛杉矶）— **¥8.86/月** · [核验库存](https://vps0.cc/#overview?plan=store-softshellweb-q6p4j4)
- **[新补货]** SoftShellWeb `LXC-Ryzen-2`（全球）— **¥12.19/月** · [核验库存](https://vps0.cc/#overview?plan=store-softshellweb-1pxz54m)
- **[新补货]** SoftShellWeb `LXC - Two`（🇺🇸 美国·洛杉矶）— **¥13.86/月** · [核验库存](https://vps0.cc/#overview?plan=store-softshellweb-h3kg9r)
- **[新补货]** DediOne `20260616-KC.VPS.CN.2C2G50G-Special-25.99`（🇺🇸 美国）— **¥14.43/月** · [核验库存](https://vps0.cc/#overview?plan=store-dedione-1kd4iez)
- **[新补货]** DediOne `20260520-LAX.VPS.CN.2C2G40G-Special-25.99`（🇺🇸 美国·洛杉矶）— **¥14.43/月** · [核验库存](https://vps0.cc/#overview?plan=store-dedione-1g705go)
- **[新补货]** Bumboohost `BUMBOO#1-1`（全球）— **¥15.31/月** · [核验库存](https://vps0.cc/#overview?plan=store-bumboohost-vqpogp)
- **[新补货]** Vultr `vc2-1c-0.5gb-v6`（🇺🇸 美国·Atlanta）— **¥16.66/月** · [核验库存](https://vps0.cc/#overview?plan=vultr-atl-vc2-1c-0.5gb-v6)

---

## Top 50 性价比有货榜（月付 ≤ ¥120）

> 仅保留 `in-stock` 且等效月付 `≤ ¥120` 的常规高性价比套餐，同厂商最多展示 2 款（高配大机请前往 [VPS0.cc](https://vps0.cc/) 按配置筛选）。

| # | 厂商 | 型号 | 地区 | 配置 | 线路 / IP | 原价 | 折合月付 | 实时核验 |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | ---: | :---: |
| 1 | [DediOne](https://vps0.cc/providers/dedione) | 20250927-KC-Special-20.99 | 🇺🇸 美国 | 2GB / 40GB · 4TB | 常规线路 (175ms) | $20.99/年 | **¥11.66**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-dedione-1t0dfig) |
| 2 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) | LXC-Ryzen-1 | 全球 | 1C / 1GB / 15GB · 1 TB | 常规线路 | 起 $11.95/年 | **¥6.64**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-softshellweb-1pnzjfn) |
| 3 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) | LXC - One | 🇺🇸 美国·洛杉矶 | 1C / 1GB / 20GB · 1500 GB | 独享 IP | 起 $17.95/年 | **¥9.97**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-softshellweb-jfebw5) |
| 4 | [Iron Hosting](https://vps0.cc/providers/ironhosting) | 1GB | 🇺🇸 美国·阿什本 | 1C / 1GB / 25GB · 1.25 TB | 独享 IP | 起 $1.58/月 | **¥10.53**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-ironhosting-y2qe5h) |
| 5 | [CloudCone](https://vps0.cc/providers/cloudcone) | SSD VPS 1 | 🇺🇸 美国 | 2C / 1GB / 30GB · 4 TB | 常规线路 | 起 $26/年 | **¥14.44**/月 | [查看实时库存](https://vps0.cc/#overview?plan=cloudcone-ssd-vps-1) |
| 6 | [Webdock](https://vps0.cc/providers/webdock) | VPS Essential | 🇩🇰 丹麦 | 1C / 2GB / 15GB · 1 TB Outgoing Transfer Limit | 常规线路 | €2.15/月 | **¥15.51**/月 | [查看实时库存](https://vps0.cc/#overview?plan=webdock-vps-xeon-essential-2025-dk) |
| 7 | [KhanWebHost](https://vps0.cc/providers/khanwebhost) | CA-V4 xmas | 🇨🇦 加拿大 | 4GB / 50GB · 2 TB | 常规线路 | 起 $3/月 | **¥19.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-khanwebhost-17hvkpl) |
| 8 | [Infomaniak](https://vps0.cc/providers/infomaniak) | VPS Lite · 1 vCPU / 2 GB / 20 GB | 🇨🇭 瑞士 | 1C / 2GB / 20GB · 500 Mbit/s | 常规线路 | CHF 32.4/年 | **¥21.12**/月 | [查看实时库存](https://vps0.cc/#overview?plan=infomaniak-lite-1cpu-2gb-20gb) |
| 9 | [Cherry Servers](https://vps0.cc/providers/cherryservers) | Cloud VPS 1 (Gen 2) | 🇱🇹 立陶宛·Šiauliai | 1C / 1GB / 20GB · 1TB | 常规线路 | 起 €3/月 | **¥21.65**/月 | [查看实时库存](https://vps0.cc/#overview?plan=social-cherryservers-899-1) |
| 10 | [轻云互联](https://vps0.cc/providers/qingyunl) | 美国·晓 | 🇺🇸 美国·洛杉矶 | 0.5GB / 40GB · 不限流量 | CN2 GIA, CN2 | ¥22/月 | **¥22.00**/月 | [查看实时库存](https://vps0.cc/#overview?plan=qingyunl-sku-209) |
| 11 | [CloudCone](https://vps0.cc/providers/cloudcone) | SSD VPS 2 | 🇺🇸 美国 | 4C / 2GB / 60GB · 7 TB | 常规线路 | 起 $44/年 | **¥24.44**/月 | [查看实时库存](https://vps0.cc/#overview?plan=cloudcone-ssd-vps-2) |
| 12 | [HOSTAFRICA](https://vps0.cc/providers/hostafrica) | Linux Cloud C1 | 🇿🇦 南非 | 1C / 1GB / 20GB · Unlimited | 常规线路 | R65/月 | **¥24.87**/月 | [查看实时库存](https://vps0.cc/#overview?plan=hostafrica-south-africa-c1) |
| 13 | [轻云互联](https://vps0.cc/providers/qingyunl) | QiSuper-建站型(香港) | 🇭🇰 香港 | 2C / 1GB / 60GB · 不限流量 | CN2 GIA, CN2 | ¥30/月 | **¥30.00**/月 | [查看实时库存](https://vps0.cc/#overview?plan=qingyunl-sku-195) |
| 14 | [Contabo](https://vps0.cc/providers/contabo) | Cloud VPS 4 | 全球 | 4C / 8GB / 100GB · Unlimited Traffic* | 常规线路 | 起 €105.6/两年 | **¥31.75**/月 | [查看实时库存](https://vps0.cc/#overview?plan=contabo-cloud-vps-4) |
| 15 | [Vultr](https://vps0.cc/providers/vultr) | vc2-1c-1gb | 🇪🇸 西班牙·Madrid | 1C / 1GB / 25GB · 1024 GB | 常规线路 | $5/月 | **¥33.32**/月 | [查看实时库存](https://vps0.cc/#overview?plan=vultr-mad-vc2-1c-1gb) |
| 16 | [DediOne](https://vps0.cc/providers/dedione) | 20260606-LAX.VPS.CMIN2.1C1G10G-Special-19.99 | 🇺🇸 美国·洛杉矶 | 1GB / 10GB · 5Mbps | CMIN2 (156ms) | $19.99/年 | **¥11.10**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-dedione-ob3iwh) |
| 17 | [HostSailor](https://vps0.cc/providers/hostsailor) | Mini sailor | 🇺🇸 美国·洛杉矶 | 1C / 0.25GB / 10GB · 256GB | 常规线路 (142ms) | $2.99/月 | **¥19.93**/月 | [查看实时库存](https://vps0.cc/#overview?plan=hostsailor-kvm-vps-ssd-mini-sailor) |
| 18 | [Vultr](https://vps0.cc/providers/vultr) | vc2-1c-0.5gb | 🇺🇸 美国·New Jersey | 1C / 0.5GB / 10GB · 512 GB | 常规线路 (299ms) | $3.5/月 | **¥23.33**/月 | [查看实时库存](https://vps0.cc/#overview?plan=vultr-ewr-vc2-1c-0.5gb) |
| 19 | [HostSailor](https://vps0.cc/providers/hostsailor) | Sailor | 🇺🇸 美国·洛杉矶 | 2C / 0.5GB / 15GB · 512GB | 常规线路 (142ms) | $4.99/月 | **¥33.26**/月 | [查看实时库存](https://vps0.cc/#overview?plan=hostsailor-kvm-vps-ssd-sailor) |
| 20 | [ExtraVM](https://vps0.cc/providers/extravm) | 1GB RAM | 🇯🇵 日本·东京 | 1C / 1GB / 15GB · 1TB | 常规线路 (44ms) | $5/月 | **¥33.32**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-extravm-1vh2rta) |
| 21 | [Innova Communications](https://vps0.cc/providers/innovacommunications) | 1GB-1C | 全球 | 1C / 1GB / 10GB · 150mbps | 常规线路 | £1/月 | **¥8.66**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-innovacommunications-66ok0r) |
| 22 | [MHYIDC](https://vps0.cc/providers/mhyidc) | TW-HKG - 512M | 🇭🇰 香港 | 1C / 0.5GB / 10GB | 原生 IP | 起 ¥12.99/月 | **¥12.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-mhyidc-14t7xvz) |
| 23 | [Lamhosting](https://vps0.cc/providers/lamhosting) | HKLR-Zero | 🇭🇰 香港 | 1C / 0.5GB / 10GB · 512G 单向 | 常规线路 | 起 ¥12.99/月 | **¥12.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-lamhosting-pqq8tv) |
| 24 | [Bumboohost](https://vps0.cc/providers/bumboohost) | BUMBOO#1-1 | 全球 | 1C / 1GB / 20GB · 200Mbps | 常规线路 | VND 60000/月 | **¥15.31**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-bumboohost-vqpogp) |
| 25 | [Cloudzy](https://vps0.cc/providers/cloudzy) | Cloud VPS · 512 MB | 全球 | 1C / 0.5GB / 20GB · 1 TB | 常规线路 | $2.48/月 | **¥16.53**/月 | [查看实时库存](https://vps0.cc/#overview?plan=cloudzy-cloud-vps-512mb) |
| 26 | [Iron Hosting](https://vps0.cc/providers/ironhosting) | 2GB | 🇺🇸 美国·阿什本 | 1C / 2GB / 30GB · 2 TB | 独享 IP | 起 $2.58/月 | **¥17.19**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-ironhosting-1sqvrqg) |
| 27 | [Innova Communications](https://vps0.cc/providers/innovacommunications) | 2GB-2C | 全球 | 2C / 2GB / 20GB · 250mbps | 常规线路 | £2/月 | **¥17.32**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-innovacommunications-1oj0lea) |
| 28 | [Ciallo Networks](https://vps0.cc/providers/ciallonetworks) | Lite | 🇩🇪 德国·法兰克福 | 1C / 0.5GB / 4GB · 500 GB | 常规线路 | ¥19.9/月 | **¥19.90**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-ciallonetworks-git4l7) |
| 29 | [Lamhosting](https://vps0.cc/providers/lamhosting) | HKCR-A | 🇭🇰 香港 | 1C / 1GB / 20GB · 512G 单向 | 常规线路 | 起 ¥19.99/月 | **¥19.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-lamhosting-w3fth6) |
| 30 | [MHYIDC](https://vps0.cc/providers/mhyidc) | HK BGP - 512M | 🇭🇰 香港 | 1C / 0.5GB / 20GB | BGP | 起 ¥19.99/月 | **¥19.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-mhyidc-1ke0n1i) |
| 31 | [TotHost](https://vps0.cc/providers/tothost) | TOT K Lite | 全球 | 1C / 0.5GB / 8GB · Unlimited TRAFFIC | 常规线路 | 起 $3/月 | **¥19.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-tothost-15rkx1f) |
| 32 | [Bumboohost](https://vps0.cc/providers/bumboohost) | BUMBOO#1-2 | 全球 | 1C / 2GB / 25GB · 200Mbps | 常规线路 | VND 80000/月 | **¥20.41**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-bumboohost-uwqvds) |
| 33 | [Cloudzy](https://vps0.cc/providers/cloudzy) | Cloud VPS · 1 GB | 全球 | 1C / 1GB / 25GB · 1 TB | 常规线路 | $3.48/月 | **¥23.19**/月 | [查看实时库存](https://vps0.cc/#overview?plan=cloudzy-cloud-vps-1gb) |
| 34 | [TotHost](https://vps0.cc/providers/tothost) | TOT K11 | 全球 | 1C / 1GB / 20GB · Unlimited TRAFFIC | 常规线路 | 起 $3.56/月 | **¥23.73**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-tothost-1v4lap2) |
| 35 | [Ciallo Networks](https://vps0.cc/providers/ciallonetworks) | Lite | 🇭🇰 香港 | 1C / 2GB / 20GB · 1 TB | 常规线路 | ¥23.9/月 | **¥23.90**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-ciallonetworks-krukd9) |
| 36 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 美国9929精品网 - 美国原生ip | 🇺🇸 美国·洛杉矶 | 1C / 1GB / 10GB · 400GB | AS9929, 原生 IP | ¥299/年 | **¥24.92**/月 | [查看实时库存](https://vps0.cc/#overview?plan=lisahost-66) |
| 37 | [Servarica](https://vps0.cc/providers/servarica) | V2 Shared SLIM Slice 2 | 🇨🇦 加拿大·蒙特利尔 | 2C / 2GB / 60GB · 250mbps | 常规线路 | $4/月 | **¥26.66**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-servarica-sku-698) |
| 38 | [Contabo](https://vps0.cc/providers/contabo) | Storage VPS 10 | 全球 | 2C / 4GB / 300GB · Unlimited Traffic* | 常规线路 | 起 €105.6/两年 | **¥31.75**/月 | [查看实时库存](https://vps0.cc/#overview?plan=contabo-storage-vps-10) |
| 39 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 美国4837三网大陆回程优化 - 双ISP家宽住宅美国原生IP | 🇺🇸 美国·洛杉矶 | 1C / 1GB / 10GB · 600GB | AS4837, 大陆优化, 原生 IP | ¥399/年 | **¥33.25**/月 | [查看实时库存](https://vps0.cc/#overview?plan=lisahost-52) |
| 40 | [Akamai Cloud (Linode)](https://vps0.cc/providers/linode) | Nanode 1GB | 🇪🇸 西班牙·Madrid | 1C / 1GB / 25GB · 1000 GB 出站 | 常规线路 | $5/月 | **¥33.32**/月 | [查看实时库存](https://vps0.cc/#overview?plan=linode-es-mad-g6-nanode-1) |
| 41 | [Tudcloud](https://vps0.cc/providers/tudcloud) | HK.KVM.1C1G | 🇭🇰 香港 | 1C / 1GB / 10GB · 3Mbps | CN2 GIA, CN2 | 起 $5/月 | **¥33.32**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-tudcloud-68rjac) |
| 42 | [Servarica](https://vps0.cc/providers/servarica) | V2 Shared SLIM Slice 4 | 🇨🇦 加拿大·蒙特利尔 | 4C / 4GB / 120GB · 250mbps | 常规线路 | $6/月 | **¥39.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-servarica-sku-699) |
| 43 | [Akamai Cloud (Linode)](https://vps0.cc/providers/linode) | Nanode 1GB | 🇮🇩 印度尼西亚·Jakarta | 1C / 1GB / 25GB · 1000 GB 出站 | 常规线路 | $6/月 | **¥39.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=linode-id-cgk-g6-nanode-1) |
| 44 | [AkkoCloud](https://vps0.cc/providers/akkocloud) | 英国伦敦KVM-CN2-A2 mini 年付特惠套餐 | 🇬🇧 英国 | 1C / 1GB / 15GB · 1000Mbps | CN2 | ¥499/年 | **¥41.58**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-akkocloud-sku-153) |
| 45 | [Tamago Network](https://vps0.cc/providers/tamagonetwork) | HKBN.NAT.2500M.VPS.7 | 全球 | 1C / 1GB / 10GB · 5000 GB | HKBN, 动态 IP, 独享 IP | 起 $10/月 | **¥66.65**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-tamagonetwork-k2yc55) |
| 46 | [Host Addon](https://vps0.cc/providers/hostaddon) | HAMK - VPS 2 | 🇲🇰 北马其顿 | 2C / 2GB / 40GB · 10 Gbit | 常规线路 | 起 $11.99/月 | **¥79.91**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-hostaddon-1wnta6a) |
| 47 | [Misaka Network](https://vps0.cc/providers/misaka) | S2N-1C1G | 🇺🇸 美国·圣何塞 | 1C / 1GB / 16GB · 1 TB Higher direction | 常规线路 (158ms) | $6/月 | **¥39.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=misaka-sanjose-s2n-1c1g-premium) |
| 48 | [Misaka Network](https://vps0.cc/providers/misaka) | S2N-1C2G | 🇺🇸 美国·西雅图 | 1C / 2GB / 32GB · 2 TB Higher direction | 常规线路 (125ms) | $10/月 | **¥66.65**/月 | [查看实时库存](https://vps0.cc/#overview?plan=misaka-seattle-s2n-1c2g-premium) |
| 49 | [OrangeVPS](https://vps0.cc/providers/orangevps) | BASIC-US-2 | 🇺🇸 美国 | 2C / 4GB / 40GB · 4 TB | 常规线路 | 起 $6/月 | **¥39.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-orangevps-wighv0) |
| 50 | [HOSTAFRICA](https://vps0.cc/providers/hostafrica) | Linux Cloud C2 | 🇿🇦 南非 | 1C / 2GB / 50GB · Unlimited | 常规线路 | R107.5/月 | **¥41.13**/月 | [查看实时库存](https://vps0.cc/#overview?plan=hostafrica-south-africa-c2) |

---

## 分类榜单

- **三网优化线路（CN2 GIA / AS9929 / CMIN2 / HiNet）Top 30**：[docs/cn-optimized.md](./docs/cn-optimized.md) · [在线筛选](https://vps0.cc/vps/cn2-gia)
- **原生 IP / 家宽住宅 IP Top 30**（跨境与流媒体兼容性更佳）：[docs/native-ip.md](./docs/native-ip.md) · [在线筛选](https://vps0.cc/vps/native-ip)
- **入门低价（月均 ≤ ¥35）Top 30**：[docs/budget-vps.md](./docs/budget-vps.md) · [捡漏区](https://vps0.cc/deals)
- **按地区直达（JP / HK / US / SG）**：[docs/regions.md](./docs/regions.md) · [日本](https://vps0.cc/vps/jp) · [香港](https://vps0.cc/vps/hk) · [美国](https://vps0.cc/vps/us) · [新加坡](https://vps0.cc/vps/sg)

### 三网优化线路 Top 10 速览

| # | 厂商 | 型号 | 地区 | 配置 | 线路 / IP | 原价 | 折合月付 | 实时核验 |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | ---: | :---: |
| 1 | [DediOne](https://vps0.cc/providers/dedione) | 20260606-LAX.VPS.CMIN2.1C1G10G-Special-19.99 | 🇺🇸 美国·洛杉矶 | 1GB / 10GB · 5Mbps | CMIN2 (156ms) | $19.99/年 | **¥11.10**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-dedione-ob3iwh) |
| 2 | [Lamhosting](https://vps0.cc/providers/lamhosting) | HiNet-B | 🇹🇼 台湾 | 2C / 2GB / 20GB · 2T 单向 | HiNet, 动态 IP, 共享 IP | 起 ¥29.99/月 | **¥29.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=lamhosting-hinet-b) |
| 3 | [TooServer](https://vps0.cc/providers/tooserver) | 轻量型 40M | 🇹🇼 台湾·台中 | 2C / 2GB / 20GB · 不限流量 | HiNet, 中华电信, 独享固定 IP (23ms) | ¥350/月 | **¥350.00**/月 | [查看实时库存](https://vps0.cc/#overview?plan=tooserver-tch-40) |
| 4 | [轻云互联](https://vps0.cc/providers/qingyunl) | QiSuper-建站型(香港) | 🇭🇰 香港 | 2C / 1GB / 60GB · 不限流量 | CN2 GIA, CN2 | ¥30/月 | **¥30.00**/月 | [查看实时库存](https://vps0.cc/#overview?plan=qingyunl-sku-195) |
| 5 | [DediOne](https://vps0.cc/providers/dedione) | LAX.VPS.CN2.1C1G10G-Annual | 🇺🇸 美国·洛杉矶 | 1GB / 10GB · 500GB | CN2 GIA, CN2 (153ms) | $59/年 | **¥32.77**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-dedione-o95u05) |
| 6 | [BandwagonHost](https://vps0.cc/providers/bandwagonhost) | SPECIAL 40G KVM PROMO V5 - CN2 GIA ECOMMERCE ... | 🇨🇦 加拿大·Vancouver | 3C / 2GB / 40GB · 2000 GB | CN2 GIA, CN2 | $89.99/季 | **¥199.92**/月 | [查看实时库存](https://vps0.cc/#overview?plan=social-bandwagonhost-88-cabc-1) |
| 7 | [BandwagonHost](https://vps0.cc/providers/bandwagonhost) | SPECIAL 40G KVM PROMO V5 - CN2 GIA ECOMMERCE ... | 🇦🇪 阿联酋·Dubai | 3C / 2GB / 40GB · 2000 GB | CN2 GIA, CN2 | $89.99/季 | **¥199.92**/月 | [查看实时库存](https://vps0.cc/#overview?plan=social-bandwagonhost-88-aedxb-1) |
| 8 | [轻云互联](https://vps0.cc/providers/qingyunl) | QiMini-轻量级(香港) | 🇭🇰 香港 | 1C / 0.5GB / 40GB · 不限流量 | CN2 GIA, CN2 | ¥25/月 | **¥25.00**/月 | [查看实时库存](https://vps0.cc/#overview?plan=qingyunl-sku-194) |
| 9 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 日本原生IP大带宽VPS - 大陆优化网络 | 🇯🇵 日本 | 1C / 1GB / 10GB · 600GB | 大陆优化, 原生 IP | ¥499/年 | **¥41.58**/月 | [查看实时库存](https://vps0.cc/#overview?plan=lisahost-96) |
| 10 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 美国9929精品网 - 美国原生ip | 🇺🇸 美国·洛杉矶 | 1C / 1GB / 10GB · 400GB | AS9929, 原生 IP | ¥299/年 | **¥24.92**/月 | [查看实时库存](https://vps0.cc/#overview?plan=lisahost-66) |

### 月均 ≤ ¥35 性价比 Top 10 速览

| # | 厂商 | 型号 | 地区 | 配置 | 线路 / IP | 原价 | 折合月付 | 实时核验 |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | ---: | :---: |
| 1 | [DediOne](https://vps0.cc/providers/dedione) | 20260606-LAX.VPS.CMIN2.1C1G10G-Special-19.99 | 🇺🇸 美国·洛杉矶 | 1GB / 10GB · 5Mbps | CMIN2 (156ms) | $19.99/年 | **¥11.10**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-dedione-ob3iwh) |
| 2 | [Lamhosting](https://vps0.cc/providers/lamhosting) | HiNet-B | 🇹🇼 台湾 | 2C / 2GB / 20GB · 2T 单向 | HiNet, 动态 IP, 共享 IP | 起 ¥29.99/月 | **¥29.99**/月 | [查看实时库存](https://vps0.cc/#overview?plan=lamhosting-hinet-b) |
| 3 | [轻云互联](https://vps0.cc/providers/qingyunl) | QiSuper-建站型(香港) | 🇭🇰 香港 | 2C / 1GB / 60GB · 不限流量 | CN2 GIA, CN2 | ¥30/月 | **¥30.00**/月 | [查看实时库存](https://vps0.cc/#overview?plan=qingyunl-sku-195) |
| 4 | [DediOne](https://vps0.cc/providers/dedione) | LAX.VPS.CN2.1C1G10G-Annual | 🇺🇸 美国·洛杉矶 | 1GB / 10GB · 500GB | CN2 GIA, CN2 (153ms) | $59/年 | **¥32.77**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-dedione-o95u05) |
| 5 | [轻云互联](https://vps0.cc/providers/qingyunl) | QiMini-轻量级(香港) | 🇭🇰 香港 | 1C / 0.5GB / 40GB · 不限流量 | CN2 GIA, CN2 | ¥25/月 | **¥25.00**/月 | [查看实时库存](https://vps0.cc/#overview?plan=qingyunl-sku-194) |
| 6 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 美国9929精品网 - 美国原生ip | 🇺🇸 美国·洛杉矶 | 1C / 1GB / 10GB · 400GB | AS9929, 原生 IP | ¥299/年 | **¥24.92**/月 | [查看实时库存](https://vps0.cc/#overview?plan=lisahost-66) |
| 7 | [丽萨主机 (LisaHost)](https://vps0.cc/providers/lisahost) | 美国4837三网大陆回程优化 - 双ISP家宽住宅美国原生IP | 🇺🇸 美国·洛杉矶 | 1C / 1GB / 10GB · 600GB | AS4837, 大陆优化, 原生 IP | ¥399/年 | **¥33.25**/月 | [查看实时库存](https://vps0.cc/#overview?plan=lisahost-52) |
| 8 | [ExtraVM](https://vps0.cc/providers/extravm) | 1GB RAM | 🇯🇵 日本·东京 | 1C / 1GB / 15GB · 1TB | 常规线路 (44ms) | $5/月 | **¥33.32**/月 | [查看实时库存](https://vps0.cc/#overview?plan=store-extravm-1vh2rta) |
| 9 | [HostSailor](https://vps0.cc/providers/hostsailor) | Mini sailor | 🇺🇸 美国·洛杉矶 | 1C / 0.25GB / 10GB · 256GB | 常规线路 (142ms) | $2.99/月 | **¥19.93**/月 | [查看实时库存](https://vps0.cc/#overview?plan=hostsailor-kvm-vps-ssd-mini-sailor) |
| 10 | [HostSailor](https://vps0.cc/providers/hostsailor) | Sailor | 🇺🇸 美国·洛杉矶 | 2C / 0.5GB / 15GB · 512GB | 常规线路 (142ms) | $4.99/月 | **¥33.26**/月 | [查看实时库存](https://vps0.cc/#overview?plan=hostsailor-kvm-vps-ssd-sailor) |

---

## 命令行一键查 IP 纯净度

新购 VPS 连上 SSH 后直接执行，返回公网 IP 风险评分、原生/广播识别、RBL 黑名单命中及分享链接（零第三方依赖）：

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/scripts/vps0-ip-check.sh)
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
- **提交漏收录厂商**：[Submit Provider Issue](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=submit-provider.yml)
- **提交实测 / 路由报告**：[Benchmark Report Issue](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=benchmark-report.yml)
- **交流与选型讨论**：[GitHub Discussions](https://github.com/e-laniakea/awesome-vps-stock/discussions)

数据自动同步自 [VPS0.cc](https://vps0.cc/)，价格与库存以各厂商官网结账页为准。
