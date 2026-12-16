# Awesome VPS Stock

[English](./README_EN.md) · [vps0.cc](https://vps0.cc/) · [捡漏区](https://vps0.cc/deals) · [IP 纯净度](https://vps0.cc/ipcheck) · [线路测评](https://vps0.cc/reviews) · [Atom RSS](./feed.xml)

[![Auto Update](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml/badge.svg)](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml)
![Providers](https://img.shields.io/badge/Providers-543-1d4ed8?style=flat-square)
![Plans](https://img.shields.io/badge/Plans-13434-0f766e?style=flat-square)
![In Stock](https://img.shields.io/badge/In%20Stock-10697-15803d?style=flat-square)
![Updated](https://img.shields.io/badge/Updated-2026--12--16%2013%3A36-475569?style=flat-square)

每 12 小时同步全球 **543 家厂商 / 13434 款套餐**（当前有货 **10697** 款），统一折算成月付人民币（`2026-12-16 13:36` UTC+8）。

交互筛选、历史价格与补货提醒直接用主站 **[vps0.cc](https://vps0.cc/)**；本仓库放精简榜单、异动记录、JSON 快照和终端查 IP 脚本。

---

## 近期补货 / 降价

> 完整记录：[docs/daily-movers.md](./docs/daily-movers.md) · RSS：`https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/feed.xml`

- **降价 -50%** · TovaHub `Core 4`（EU）— ¥133.16 -> **¥66.34/月** · [查看](https://vps0.cc/#overview?plan=tovahub-v153-eu)
- **新补货** · LaLa IDC `德國\|kvm\|v4NAT\|獨立v6`（德国）— **¥4.00/月** · [查看](https://vps0.cc/#overview?plan=expwh-lalaidc-sku-197)
- **新补货** · Servitro `$1 Server`（德国·法兰克福）— **¥6.70/月** · [查看](https://vps0.cc/#overview?plan=expwh-servitro-sku-53)
- **新补货** · HostEONS `Gigabit KVM VPS 1`（全球）— **¥11.73/月** · [查看](https://vps0.cc/#overview?plan=expwh-hosteons-sku-77)
- **新补货** · TechnoVM `HKG-HKBN-NAT-512`（香港）— **¥12.50/月** · [查看](https://vps0.cc/#overview?plan=expwh-technovm-sku-48)

---

## 有货性价比榜（月付 ≤ ¥120）

只列当前有货的常规配置，每家厂商最多取 2 款。高配独服去 [vps0.cc](https://vps0.cc/) 按配置筛。

| # | 厂商 / 型号 | 地区 | 配置 | 线路 / IP | 折合月付 |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 1 | [ITLDC](https://vps0.cc/providers/itldc) · [SOF HD VDS 100G](https://vps0.cc/#overview?plan=sheet-itldc-sof-hd-vds-100g-eu2-sof-1-0-5-100-mo) | 保加利亚·Sofia | 1C 0.5G 100G | 196ms | **¥9.6**/月 (€1.33/月) |
| 2 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [德国9929云 \| 2核-2G-1024M](https://vps0.cc/#overview?plan=yanhuoidc-1moeseo) | 德国 | 2C 2G 60G · 500G | AS9929 · 226ms | **¥30**/月 |
| 3 | [LaLa IDC](https://vps0.cc/providers/lalaidc) · [德國\|kvm\|v4NAT\|獨立v6](https://vps0.cc/#overview?plan=expwh-lalaidc-sku-197) | 德国 | 1C 0.375G · 1T | 独享 IP · 共享 IP | **¥4**/月 |
| 4 | [UQIDC](https://vps0.cc/providers/uqidc) · [KC-IPv6-1G](https://vps0.cc/#overview?plan=uqidc-1gnmspz) | 美国·堪萨斯城 | 1C 1G 10G · 1TB | — | **¥5**/月 |
| 5 | [Servitro](https://vps0.cc/providers/servitro) · [$1 Server](https://vps0.cc/#overview?plan=expwh-servitro-sku-53) | 德国·法兰克福 | 1C 1G 10G · 1 TB | — | **¥6.7**/月 ($12/年) |
| 6 | [梦云互联](https://vps0.cc/providers/mengyun) · [新用户年费特惠【2-2】](https://vps0.cc/#overview?plan=mengyun-1cb74j7) | 全球 | 2C 2G 40G · 不限 | — | **¥8.25**/月 (起¥99/年) |
| 7 | [TNAHosting](https://vps0.cc/providers/tnahosting) · [SSD KVM 1GB](https://vps0.cc/#overview?plan=sheet-tnahosting-ssd-kvm-1gb-2-1-30-yr) | 全球 | 2C 1G 30G · 15 TB | — | **¥8.93**/月 ($16/年) |
| 8 | [UQIDC](https://vps0.cc/providers/uqidc) · [KC-IPv6-2G](https://vps0.cc/#overview?plan=uqidc-13c2pxc) | 美国·堪萨斯城 | 1C 2G 30G · 2TB | — | **¥10**/月 |
| 9 | [Nuyek](https://vps0.cc/providers/nuyek) · [VPS-1](https://vps0.cc/#overview?plan=sheet-nuyek-vps-1-highland-il-usa-1-1-20-yr) | 美国·Highland | 1C 1G 20G · 4TB | — | **¥10.02**/月 ($17.95/年) |
| 10 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) · [LXC - One](https://vps0.cc/#overview?plan=store-softshellweb-jfebw5) | 美国·洛杉矶 | 1C 1G 20G · 1500 GB | 独享 IP | **¥10.02**/月 (起$17.95/年) |

<details>
<summary>展开查看 #11 – #50（共 50 款 · <a href="./docs/top50.md">独立完整页</a>）</summary>

| # | 厂商 / 型号 | 地区 | 配置 | 线路 / IP | 折合月付 |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 11 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [美国4837 [限时购]](https://vps0.cc/#overview?plan=wenaiyun-1m54l2t) | 美国 | 1C 1G 20G · 200G | AS4837 | **¥13.33**/月 (起¥160/年) |
| 12 | [UpNet](https://vps0.cc/providers/upnet) · [VIETNAM SSD 1](https://vps0.cc/#overview?plan=sheet-upnet-vietnam-ssd-1-1-1-20-mo) | 越南 | 1C 1G 20G · 2 TB | — | **¥13.4**/月 ($2/月) |
| 13 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) · [LXC - Two](https://vps0.cc/#overview?plan=store-softshellweb-h3kg9r) | 美国·洛杉矶 | 2C 2G 30G · 2500 GB | 独享 IP | **¥13.93**/月 (起$24.95/年) |
| 14 | [CloudCone](https://vps0.cc/providers/cloudcone) · [SSD VPS 1](https://vps0.cc/#overview?plan=cloudcone-ssd-vps-1) | 美国 | 2C 1G 30G · 4 TB | — | **¥14.52**/月 (起$26/年) |
| 15 | [Webdock](https://vps0.cc/providers/webdock) · [VPS Essential](https://vps0.cc/#overview?plan=webdock-vps-xeon-essential-2025-dk) | 丹麦 | 1C 2G 15G · 1 TB | — | **¥15.51**/月 (€2.15/月) |
| 16 | [Chunkserve](https://vps0.cc/providers/chunkserve) · [Xeon Standard 2](https://vps0.cc/#overview?plan=expwh-chunkserve-sku-13) | 荷兰 | 2C 2G 25G · 5TB | — | **¥17.97**/月 (起€2.49/月) |
| 17 | [KhanWebHost](https://vps0.cc/providers/khanwebhost) · [CA-V4 xmas](https://vps0.cc/#overview?plan=store-khanwebhost-17hvkpl) | 加拿大 | 4G 50G · 2 TB | — | **¥20.1**/月 (起$3/月) |
| 18 | [Infomaniak](https://vps0.cc/providers/infomaniak) · [VPS Lite · 1 vCPU / 2 GB / 20…](https://vps0.cc/#overview?plan=infomaniak-lite-1cpu-2gb-20gb) | 瑞士 | 1C 2G 20G · 500 Mbit/s | — | **¥20.85**/月 (CHF 32.4/年) |
| 19 | [KAGOYA CLOUD VPS](https://vps0.cc/providers/kagoya) · [NVMe 1GB](https://vps0.cc/#overview?plan=kagoya-nvme-1gb) | 日本 | 1C 1G 100G | — | **¥20.96**/月 (JP¥6072/年) |
| 20 | [FreakHosting](https://vps0.cc/providers/freakhosting) · [BVPS-2](https://vps0.cc/#overview?plan=sheet-freakhosting-bvps-2-frankfurt-2-2-50-mo) | 德国·Frankfurt | 2C 2G 50G · 10Gbps | — | **¥21.57**/月 (€2.99/月) |
| 21 | [Cherry Servers](https://vps0.cc/providers/cherryservers) · [Cloud VPS 1 (Gen 2)](https://vps0.cc/#overview?plan=social-cherryservers-899-1) | 立陶宛·Šiauliai | 1C 1G 20G · 1TB | — | **¥21.65**/月 (起€3/月) |
| 22 | [宝乐云](https://vps0.cc/providers/baoleyun) · [新加坡金牌云—2核2G](https://vps0.cc/#overview?plan=baoleyun-18di56u) | 新加坡 | 2C 2G | — | **¥22**/月 |
| 23 | [HostDZire](https://vps0.cc/providers/hostdzire) · [IN Cloud VPS #1](https://vps0.cc/#overview?plan=sheet-hostdzire-in-cloud-vps-1-in-cloud-1-2-25-mo) | 印度·Mumbai | 1C 2G 25G · 1TB | — | **¥25.42**/月 (₹349/月) |
| 24 | [KAGOYA CLOUD VPS](https://vps0.cc/providers/kagoya) · [NVMe 2GB](https://vps0.cc/#overview?plan=kagoya-nvme-2gb) | 日本 | 2C 2G 200G | — | **¥29.61**/月 (JP¥8580/年) |
| 25 | [轻云互联](https://vps0.cc/providers/qingyunl) · [QiSuper-建站型(香港)](https://vps0.cc/#overview?plan=qingyunl-sku-195) | 香港 | 2C 1G 60G · 不限 | CN2 GIA · CN2 | **¥30**/月 |
| 26 | [融兴云机](https://vps0.cc/providers/kvidc) · [马来西亚BGP 2H2G](https://vps0.cc/#overview?plan=kvidc-pw3y9m) | 马来 | 2C 2G 60G · 10Mbps | BGP | **¥30**/月 |
| 27 | [Vultr](https://vps0.cc/providers/vultr) · [vc2-1c-1gb](https://vps0.cc/#overview?plan=vultr-mex-vc2-1c-1gb) | 墨西哥·Mexico… | 1C 1G 25G · 1024 GB | — | **¥33.5**/月 ($5/月) |
| 28 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [韩国.首尔.LCS](https://vps0.cc/#overview?plan=wenaiyun-i5i2v9) | 韩国·首尔 | 1C 1G 40G · 4096GB | — | **¥34**/月 |
| 29 | [不二云](https://vps0.cc/providers/cb2) · [ECS·日本精品.大带宽](https://vps0.cc/#overview?plan=cb2-1r5np74) | 日本 | 1C 1G 500G · 500G | — | **¥35**/月 |
| 30 | [DediOne](https://vps0.cc/providers/dedione) · [20260520-LAX.VPS.CN.2C2G40G-S…](https://vps0.cc/#overview?plan=store-dedione-1g705go) | 美国·洛杉矶 | 2G 40G · 200Mbps | 156ms | **¥14.51**/月 ($25.99/年) |
| 31 | [Lycheen](https://vps0.cc/providers/lycheen) · [US-SLC Lite V1 Tall](https://vps0.cc/#overview?plan=expwh-lycheen-sku-45) | 美国 | 1C 1G 10G · 1 Gbps | BGP · 146ms | **¥14.8**/月 |
| 32 | [DediOne](https://vps0.cc/providers/dedione) · [LAX.VPS.CMIN2.1C1G10G-Annual](https://vps0.cc/#overview?plan=store-dedione-uxbi6z) | 美国·洛杉矶 | 1G 10G · 500GB | CMIN2 · 153ms | **¥16.75**/月 ($29.99/年) |
| 33 | [HostSailor](https://vps0.cc/providers/hostsailor) · [Mini sailor](https://vps0.cc/#overview?plan=hostsailor-kvm-vps-ssd-mini-sailor) | 美国·洛杉矶 | 1C 0.25G 10G · 256GB | 142ms | **¥20.04**/月 ($2.99/月) |
| 34 | [HostSailor](https://vps0.cc/providers/hostsailor) · [Sailor](https://vps0.cc/#overview?plan=hostsailor-kvm-vps-ssd-sailor) | 美国·洛杉矶 | 2C 0.5G 15G · 512GB | 142ms | **¥33.44**/月 ($4.99/月) |
| 35 | [ExtraVM](https://vps0.cc/providers/extravm) · [1GB RAM](https://vps0.cc/#overview?plan=store-extravm-18nmnur) | 新加坡 | 1C 1G 15G · 1TB | 31ms | **¥33.5**/月 ($5/月) |
| 36 | [BackWaves](https://vps0.cc/providers/backwaves) · [TKY \| BGP \| IIJ 01](https://vps0.cc/#overview?plan=expwh-backwaves-sku-7) | 日本·东京 | 2C 2G 15G · 1000 Mbps | IIJ · BGP · 50ms | **¥34.12**/月 (起HK$39.9/月) |
| 37 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [美国CN2云 \| 2核-2G-500M](https://vps0.cc/#overview?plan=yanhuoidc-1ttav56) | 美国 | 2C 2G 60G · 512G | CN2 · 142ms | **¥35**/月 |
| 38 | [VirMach](https://vps0.cc/providers/virmach) · [Value+ LITE](https://vps0.cc/#overview?plan=sheet-virmach-value-lite-1-0-5-10-yr) | 全球 | 1C 0.5G 10G | — | **¥6.7**/月 ($12/年) |
| 39 | [Innova Communicat…](https://vps0.cc/providers/innovacommunications) · [1GB-1C](https://vps0.cc/#overview?plan=store-innovacommunications-66ok0r) | 全球 | 1C 1G 10G · 150mbps | — | **¥8.61**/月 (£1/月) |
| 40 | [Hostodo](https://vps0.cc/providers/hostodo) · [EPYC-1G1C16GN](https://vps0.cc/#overview?plan=sheet-hostodo-epyc-1g1c16gn-1-1-20-yr) | 全球 | 1C 1G 20G · 3072GB | — | **¥11.17**/月 ($20/年) |
| 41 | [HostEONS](https://vps0.cc/providers/hosteons) · [Gigabit KVM VPS 1](https://vps0.cc/#overview?plan=expwh-hosteons-sku-77) | 全球 | 1C 1G 10G · 1 TB | — | **¥11.73**/月 (起$21/年) |
| 42 | [HostFactor](https://vps0.cc/providers/hostfactor) · [NVMe SSD 10 GB](https://vps0.cc/#overview?plan=sheet-hostfactor-nvme-ssd-10-gb-1-1-10-mo) | 全球 | 1C 1G 10G · 1 TB | — | **¥11.98**/月 (€1.66/月) |
| 43 | [TechnoVM](https://vps0.cc/providers/technovm) · [HKG-HKBN-NAT-512](https://vps0.cc/#overview?plan=expwh-technovm-sku-48) | 香港 | 1C 0.5G 5G · 1Gbps | HKBN · NAT | **¥12.5**/月 (¥37.5/季) |
| 44 | [Caliber Node](https://vps0.cc/providers/calibernode) · [VPS 1](https://vps0.cc/#overview?plan=sheet-calibernode-vps-1-1-1-10-qtr) | 全球 | 1C 1G 10G · 1 TB | — | **¥12.73**/月 ($5.7/季) |
| 45 | [MHYIDC](https://vps0.cc/providers/mhyidc) · [TW-HKG - 512M](https://vps0.cc/#overview?plan=store-mhyidc-14t7xvz) | 香港 | 1C 0.5G 10G | 原生 IP | **¥12.99**/月 |
| 46 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HKLR-Zero](https://vps0.cc/#overview?plan=store-lamhosting-pqq8tv) | 香港 | 1C 0.5G 10G · 512G 单向 | — | **¥12.99**/月 |
| 47 | [TNAHosting](https://vps0.cc/providers/tnahosting) · [SSD KVM 2GB](https://vps0.cc/#overview?plan=sheet-tnahosting-ssd-kvm-2gb-2-2-50-yr) | 全球 | 2C 2G 50G · 20 TB | — | **¥13.4**/月 ($24/年) |
| 48 | [HostNamaste](https://vps0.cc/providers/hostnamaste) · [OpenVZ-256](https://vps0.cc/#overview?plan=expwh-hostnamaste-sku-42) | 全球 | 1C 0.25G 10G · 256 GB | — | **¥13.4**/月 (起$24/年) |
| 49 | [HostEONS](https://vps0.cc/providers/hosteons) · [RYZEN 512 MB](https://vps0.cc/#overview?plan=expwh-hosteons-sku-119) | 美国 | 1C 0.5G 10G · 500 GB | — | **¥13.4**/月 (起$24/年) |
| 50 | [VPSGOD](https://vps0.cc/providers/vpsgod) · [KVM-256MB-YR](https://vps0.cc/#overview?plan=expwh-vpsgod-sku-115) | 荷兰 | 2C 0.25G 10G | — | **¥13.96**/月 (起$25/年) |

</details>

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

| # | 厂商 / 型号 | 地区 | 配置 | 线路 / IP | 折合月付 |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 1 | [慈云数据](https://vps0.cc/providers/zovps) · [美国9929高防专线](https://vps0.cc/#overview?plan=zovps-b27847) | 美国 | 1C 1G 50G · 不限 | AS9929 · 148ms | **¥55**/月 |
| 2 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [德国9929云 \| 2核-2G-1024M](https://vps0.cc/#overview?plan=yanhuoidc-1moeseo) | 德国 | 2C 2G 60G · 500G | AS9929 · 226ms | **¥30**/月 |
| 3 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [德国9929云 \| 2核-4G-1024M](https://vps0.cc/#overview?plan=yanhuoidc-68tfvu) | 德国 | 2C 4G 70G · 1000G | AS9929 · 226ms | **¥45**/月 |
| 4 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HiNet-B](https://vps0.cc/#overview?plan=lamhosting-hinet-b) | 台湾 | 2C 2G 20G · 2T 单向 | HiNet · 动态 IP | **¥29.99**/月 |
| 5 | [OneTechCloud](https://vps0.cc/providers/onetechcloud) · [US9929 2C2G-双ISP](https://vps0.cc/#overview?plan=onetechcloud-c75het) | 美国 | 2C 2G 40G · 2000 GB | AS9929 · 双 ISP | **¥68**/月 |
| 6 | [OneTechCloud](https://vps0.cc/providers/onetechcloud) · [US9929 1C1G-双ISP](https://vps0.cc/#overview?plan=onetechcloud-1v50ai1) | 美国 | 1C 1G 20G · 1000 GB | AS9929 · 双 ISP | **¥48**/月 |
| 7 | [BackWaves](https://vps0.cc/providers/backwaves) · [LAX \| BGP \| 9929 02](https://vps0.cc/#overview?plan=expwh-backwaves-sku-31) | 美国·洛杉矶 | 2C 1G 20G · 300 Mbps | AS9929 · BGP · 184ms | **¥51.23**/月 (起HK$59.9/月) |
| 8 | [TooServer](https://vps0.cc/providers/tooserver) · [轻量型 40M](https://vps0.cc/#overview?plan=tooserver-tch-40) | 台湾·台中 | 2C 2G 20G · 不限 | HiNet · 中华电信 · 23ms | **¥350**/月 |
| 9 | [轻云互联](https://vps0.cc/providers/qingyunl) · [QiSuper-建站型(香港)](https://vps0.cc/#overview?plan=qingyunl-sku-195) | 香港 | 2C 1G 60G · 不限 | CN2 GIA · CN2 | **¥30**/月 |
| 10 | [BandwagonHost](https://vps0.cc/providers/bandwagonhost) · [SPECIAL 40G KVM PROMO V5 - CN…](https://vps0.cc/#overview?plan=social-bandwagonhost-88-cabc-1) | 加拿大·Vancouv… | 3C 2G 40G · 2000 GB | CN2 GIA · CN2 | **¥201**/月 ($89.99/季) |

</details>

<details>
<summary>速览：月均 ≤ ¥35 Top 10</summary>

| # | 厂商 / 型号 | 地区 | 配置 | 线路 / IP | 折合月付 |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 1 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [德国9929云 \| 2核-2G-1024M](https://vps0.cc/#overview?plan=yanhuoidc-1moeseo) | 德国 | 2C 2G 60G · 500G | AS9929 · 226ms | **¥30**/月 |
| 2 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HiNet-B](https://vps0.cc/#overview?plan=lamhosting-hinet-b) | 台湾 | 2C 2G 20G · 2T 单向 | HiNet · 动态 IP | **¥29.99**/月 |
| 3 | [BackWaves](https://vps0.cc/providers/backwaves) · [TKY \| BGP \| IIJ 01](https://vps0.cc/#overview?plan=expwh-backwaves-sku-7) | 日本·东京 | 2C 2G 15G · 1000 Mbps | IIJ · BGP · 50ms | **¥34.12**/月 (起HK$39.9/月) |
| 4 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [美国CN2云 \| 2核-2G-500M](https://vps0.cc/#overview?plan=yanhuoidc-1ttav56) | 美国 | 2C 2G 60G · 512G | CN2 · 142ms | **¥35**/月 |
| 5 | [轻云互联](https://vps0.cc/providers/qingyunl) · [QiSuper-建站型(香港)](https://vps0.cc/#overview?plan=qingyunl-sku-195) | 香港 | 2C 1G 60G · 不限 | CN2 GIA · CN2 | **¥30**/月 |
| 6 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [美国9929高防【限时购】](https://vps0.cc/#overview?plan=wenaiyun-1na2xc5) | 美国 | 1C 1G 20G · 200G | AS9929 | **¥16.67**/月 (起¥200/年) |
| 7 | [轻云互联](https://vps0.cc/providers/qingyunl) · [QiMini-轻量级(香港)](https://vps0.cc/#overview?plan=qingyunl-sku-194) | 香港 | 1C 0.5G 40G · 不限 | CN2 GIA · CN2 | **¥25**/月 |
| 8 | [丽萨主机](https://vps0.cc/providers/lisahost) · [美国9929精品网 - 美国原生ip](https://vps0.cc/#overview?plan=lisahost-66) | 美国·洛杉矶 | 1C 1G 10G · 400GB | AS9929 · 原生 IP | **¥24.92**/月 (¥299/年) |
| 9 | [DediOne](https://vps0.cc/providers/dedione) · [LAX.VPS.CN2.1C1G10G-Annual](https://vps0.cc/#overview?plan=store-dedione-o95u05) | 美国·洛杉矶 | 1G 10G · 500GB | CN2 GIA · CN2 · 145ms | **¥32.95**/月 ($59/年) |
| 10 | [丽萨主机](https://vps0.cc/providers/lisahost) · [美国4837三网大陆回程优化 - 双ISP家宽住宅美国原生…](https://vps0.cc/#overview?plan=lisahost-52) | 美国·洛杉矶 | 1C 1G 10G · 600GB | AS4837 · 大陆优化 | **¥33.25**/月 (¥399/年) |

</details>

---

## 终端查 IP 纯净度

连上新机器直接跑一行，看风险分、原生/广播和黑名单命中（网页版带 5 节点 Ping：[vps0.cc/ipcheck](https://vps0.cc/ipcheck)）：

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/scripts/vps0-ip-check.sh)
```

支持 `[IP|域名|ASN]`、`--md`（导出论坛表格）、`--json`。

---

## 用 GitHub Actions 自建盯盘

不用买服务器：Fork 本仓库，在 [`.github/workflows/watch-my-vps.yml`](./.github/workflows/watch-my-vps.yml) 取消注释 `schedule`：

1. **Variables** 配条件：`WATCH_REGION`（如 `JP`）、`WATCH_MAX_CNY`（如 `35`）、`WATCH_ROUTE`（如 `CN2 GIA`）、`WATCH_QUERY`。
2. **Secrets** 配通知：`WEBHOOK_URL`（飞书 / 钉钉 / Discord / Bark / Server酱等）或 `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID`。

---

## 其他

- 数据快照：[`data/snapshot.json`](./data/snapshot.json) · Atom 订阅：[`feed.xml`](./feed.xml)
- 补录厂商：[Submit Provider](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=submit-provider.yml) · 投递实测：[Benchmark Report](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=benchmark-report.yml) · [Discussions](https://github.com/e-laniakea/awesome-vps-stock/discussions)

数据来自 [vps0.cc](https://vps0.cc/)，下单前请以厂商结账页为准。
