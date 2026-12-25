# Awesome VPS Stock

**[English](./README.md)** · [vps0.cc](https://vps0.cc/) · [厂商档案](https://vps0.cc/providers) · [捡漏区](https://vps0.cc/deals) · [IP 纯净度](https://vps0.cc/ipcheck) · [线路测评](https://vps0.cc/reviews) · [Atom RSS](./feed.xml)

[![Auto Update](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml/badge.svg)](https://github.com/e-laniakea/awesome-vps-stock/actions/workflows/update-vps-stock.yml)
![Providers](https://img.shields.io/badge/Providers-542-1d4ed8?style=flat-square)
![Plans](https://img.shields.io/badge/Plans-13688-0f766e?style=flat-square)
![In Stock](https://img.shields.io/badge/In%20Stock-10787-15803d?style=flat-square)
![Updated](https://img.shields.io/badge/Updated-2026--12--25%2016%3A03-475569?style=flat-square)

每 12 小时自动同步全球 **542 家厂商 / 13688 款套餐**（当前有货 **10787** 款），统一折算为月付人民币（`2026-12-25 16:03` UTC+8）；附带一行 SSH 查 IP 纯净度脚本与免费 GitHub Actions 补货盯盘模板。

交互筛选、历史价格与厂商点评直接用主站 **[vps0.cc](https://vps0.cc/)**。

---

## 一行命令查 IP 纯净度

任意 Linux / macOS / Windows 终端直接执行（纯 `curl`，无需本地执行脚本、零依赖）：

```bash
curl vps0.cc/ip                  # 查本机出口 IP 纯净度
curl vps0.cc/ip/1.1.1.1          # 查任意 IP / 域名 / ASN（如 AS13335）
curl "vps0.cc/ip?md=1"           # 输出论坛 Markdown 表格（另支持 ?json=1 / ?plain=1）
```

Windows PowerShell 请用 `irm vps0.cc/ip` · 脚本传参：`bash <(curl -sL vps0.cc/ip.sh) [IP|域名|ASN] [--md|--json|--plain]` · 网页版带 5 节点实时 Ping：[vps0.cc/ipcheck](https://vps0.cc/ipcheck)。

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

## 免费自建补货盯盘（Fork 即用）

无需服务器：Fork 本仓库，取消 [`.github/workflows/watch-my-vps.yml`](./.github/workflows/watch-my-vps.yml) 中的 `schedule` 注释即可每小时自动盯盘：

- **Variables** 配筛选：`WATCH_REGION`（如 `JP`）、`WATCH_MAX_CNY`（如 `35`）、`WATCH_ROUTE`（如 `CN2 GIA`）、`WATCH_QUERY`
- **Secrets** 配推送：`WEBHOOK_URL`（飞书 / 钉钉 / Discord / Bark / Server酱）或 `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID`
- **开放数据源**：[`data/snapshot.json`](./data/snapshot.json)（12 小时结构化快照）· [`feed.xml`](./feed.xml)（Atom RSS）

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
| 1 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [德国9929云 \| 2核-2G-1024M](https://vps0.cc/#overview?plan=yanhuoidc-1moeseo) | 德国 | 2C 2G 60G · 500G | AS9929 · 428ms | **¥30**/月 |
| 2 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HiNet-A](https://vps0.cc/#overview?plan=lamhosting-hinet-a) | 台湾 | 1C 1G 20G · 1T 单向 | HiNet · 动态 IP | **¥15.99**/月 |
| 3 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [德国9929云 \| 2核-4G-1024M](https://vps0.cc/#overview?plan=yanhuoidc-68tfvu) | 德国 | 2C 4G 70G · 1000G | AS9929 · 428ms | **¥45**/月 |
| 4 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HiNet-B](https://vps0.cc/#overview?plan=lamhosting-hinet-b) | 台湾 | 2C 2G 20G · 2T 单向 | HiNet · 动态 IP | **¥29.99**/月 |
| 5 | [OneTechCloud](https://vps0.cc/providers/onetechcloud) · [US9929 2C2G-双ISP](https://vps0.cc/#overview?plan=onetechcloud-c75het) | 美国 | 2C 2G 40G · 2000 GB | AS9929 · 双 ISP | **¥68**/月 |
| 6 | [慈云数据](https://vps0.cc/providers/zovps) · [美国9929高防专线](https://vps0.cc/#overview?plan=zovps-b27847) | 美国 | 1C 1G 50G · 不限 | AS9929 · 191ms | **¥55**/月 |
| 7 | [OneTechCloud](https://vps0.cc/providers/onetechcloud) · [US9929 1C1G-双ISP](https://vps0.cc/#overview?plan=onetechcloud-1v50ai1) | 美国 | 1C 1G 20G · 1000 GB | AS9929 · 双 ISP | **¥48**/月 |
| 8 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [香港CN2 GIA 弹性 [大宽带] 2区](https://vps0.cc/#overview?plan=wenaiyun-dwozge) | 香港 | 1C 1G 20G · 10-20M | CN2 GIA · CN2 | **¥30**/月 |
| 9 | [BandwagonHost](https://vps0.cc/providers/bandwagonhost) · [SPECIAL 40G KVM PROMO V5 - CN…](https://vps0.cc/#overview?plan=social-bandwagonhost-88-cabc-1) | 加拿大·Vancouv… | 3C 2G 40G · 2000 GB | CN2 GIA · CN2 | **¥199.61**/月 ($89.99/季) |
| 10 | [BandwagonHost](https://vps0.cc/providers/bandwagonhost) · [SPECIAL 40G KVM PROMO V5 - CN…](https://vps0.cc/#overview?plan=social-bandwagonhost-88-aedxb-1) | 阿联酋·Dubai | 3C 2G 40G · 2000 GB | CN2 GIA · CN2 | **¥199.61**/月 ($89.99/季) |

</details>

<details>
<summary>速览：月均 ≤ ¥35 Top 10</summary>

| # | 厂商 / 型号 | 地区 | 配置 | 线路 / IP | 折合月付 |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 1 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [德国9929云 \| 2核-2G-1024M](https://vps0.cc/#overview?plan=yanhuoidc-1moeseo) | 德国 | 2C 2G 60G · 500G | AS9929 · 428ms | **¥30**/月 |
| 2 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HiNet-A](https://vps0.cc/#overview?plan=lamhosting-hinet-a) | 台湾 | 1C 1G 20G · 1T 单向 | HiNet · 动态 IP | **¥15.99**/月 |
| 3 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HiNet-B](https://vps0.cc/#overview?plan=lamhosting-hinet-b) | 台湾 | 2C 2G 20G · 2T 单向 | HiNet · 动态 IP | **¥29.99**/月 |
| 4 | [BackWaves](https://vps0.cc/providers/backwaves) · [TKY \| BGP \| IIJ 01](https://vps0.cc/#overview?plan=expwh-backwaves-sku-7) | 日本·东京 | 2C 2G 15G · 1000 Mbps | IIJ · BGP · 71ms | **¥33.91**/月 (起HK$39.9/月) |
| 5 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [香港CN2 GIA 弹性 [大宽带] 2区](https://vps0.cc/#overview?plan=wenaiyun-dwozge) | 香港 | 1C 1G 20G · 10-20M | CN2 GIA · CN2 | **¥30**/月 |
| 6 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [美国9929高防【限时购】](https://vps0.cc/#overview?plan=wenaiyun-1na2xc5) | 美国 | 1C 1G 20G · 200G | AS9929 | **¥16.67**/月 (起¥200/年) |
| 7 | [彩豆云](https://vps0.cc/providers/caidouyun) · [香港CN2 GIA 弹性 [大宽带]](https://vps0.cc/#overview?plan=caidouyun-y9x9gx) | 香港 | 1C 1G 20G · 10-20M | CN2 GIA · CN2 | **¥30**/月 |
| 8 | [DediOne](https://vps0.cc/providers/dedione) · [20260705-LAX.VPS.CN2.1C1G10G-…](https://vps0.cc/#overview?plan=store-dedione-wcdzy9) | 美国·洛杉矶 | 1G 10G · 5Mbps | CN2 GIA · CN2 · 178ms | **¥19.9**/月 ($35.88/年) |
| 9 | [丽萨主机](https://vps0.cc/providers/lisahost) · [美国9929精品网 - 美国原生ip](https://vps0.cc/#overview?plan=lisahost-66) | 美国·洛杉矶 | 1C 1G 10G · 400GB | AS9929 · 原生 IP | **¥24.92**/月 (¥299/年) |
| 10 | [彩豆云](https://vps0.cc/providers/caidouyun) · [香港CN2 GIA 弹性 [不限流]](https://vps0.cc/#overview?plan=caidouyun-14ictdr) | 香港 | 1C 1G 20G · 1-20M | CN2 GIA · CN2 | **¥30**/月 |

</details>

---

## 有货性价比榜（月付 ≤ ¥120）

只列当前有货的独立 IPv4 常规配置，每家厂商最多取 2 款。高配独服或 IPv6/NAT 机型去 [vps0.cc](https://vps0.cc/) 按条件筛。

| # | 厂商 / 型号 | 地区 | 配置 | 线路 / IP | 折合月付 |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 1 | [Servitro](https://vps0.cc/providers/servitro) · [$1 Server](https://vps0.cc/#overview?plan=expwh-servitro-sku-53) | 德国·法兰克福 | 1C 1G 10G · 1 TB | — | **¥6.65**/月 ($12/年) |
| 2 | [梦云互联](https://vps0.cc/providers/mengyun) · [新用户年费特惠【2-2】](https://vps0.cc/#overview?plan=mengyun-1cb74j7) | 全球 | 2C 2G 40G · 不限 | — | **¥8.25**/月 (起¥99/年) |
| 3 | [TNAHosting](https://vps0.cc/providers/tnahosting) · [SSD KVM 1GB](https://vps0.cc/#overview?plan=sheet-tnahosting-ssd-kvm-1gb-2-1-30-yr) | 全球 | 2C 1G 30G · 15 TB | — | **¥8.87**/月 ($16/年) |
| 4 | [ITLDC](https://vps0.cc/providers/itldc) · [SOF HD VDS 100G](https://vps0.cc/#overview?plan=sheet-itldc-sof-hd-vds-100g-eu2-sof-1-0-5-100-mo) | 保加利亚·Sofia | 1C 0.5G 100G | 400ms | **¥9.66**/月 (€1.33/月) |
| 5 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) · [LXC - One](https://vps0.cc/#overview?plan=store-softshellweb-jfebw5) | 美国·洛杉矶 | 1C 1G 20G · 1500 GB | 独享 IP | **¥9.95**/月 (起$17.95/年) |
| 6 | [UpNet](https://vps0.cc/providers/upnet) · [VIETNAM SSD 1](https://vps0.cc/#overview?plan=sheet-upnet-vietnam-ssd-1-1-1-20-mo) | 越南 | 1C 1G 20G · 2 TB | — | **¥13.31**/月 ($2/月) |
| 7 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [美国4837 [限时购]](https://vps0.cc/#overview?plan=wenaiyun-1m54l2t) | 美国 | 1C 1G 20G · 200G | AS4837 | **¥13.33**/月 (起¥160/年) |
| 8 | [SoftShellWeb](https://vps0.cc/providers/softshellweb) · [LXC - Two](https://vps0.cc/#overview?plan=store-softshellweb-h3kg9r) | 美国·洛杉矶 | 2C 2G 30G · 2500 GB | 独享 IP | **¥13.84**/月 (起$24.95/年) |
| 9 | [CloudCone](https://vps0.cc/providers/cloudcone) · [SSD VPS 1](https://vps0.cc/#overview?plan=cloudcone-ssd-vps-1) | 美国 | 2C 1G 30G · 4 TB | — | **¥14.42**/月 (起$26/年) |
| 10 | [Webdock](https://vps0.cc/providers/webdock) · [VPS Essential](https://vps0.cc/#overview?plan=webdock-vps-xeon-essential-2025-dk) | 丹麦 | 1C 2G 15G · 1 TB | — | **¥15.62**/月 (€2.15/月) |

<details>
<summary>展开查看 #11 – #50（共 50 款 · <a href="./docs/top50.md">独立完整页</a>）</summary>

| # | 厂商 / 型号 | 地区 | 配置 | 线路 / IP | 折合月付 |
| :---: | :--- | :--- | :--- | :--- | ---: |
| 11 | [Chunkserve](https://vps0.cc/providers/chunkserve) · [Xeon Standard 2](https://vps0.cc/#overview?plan=expwh-chunkserve-sku-13) | 荷兰 | 2C 2G 25G · 5TB | — | **¥18.09**/月 (起€2.49/月) |
| 12 | [KhanWebHost](https://vps0.cc/providers/khanwebhost) · [CA-V4 xmas](https://vps0.cc/#overview?plan=store-khanwebhost-17hvkpl) | 加拿大 | 4G 50G · 2 TB | — | **¥19.96**/月 (起$3/月) |
| 13 | [Infomaniak](https://vps0.cc/providers/infomaniak) · [VPS Lite · 1 vCPU / 2 GB / 20…](https://vps0.cc/#overview?plan=infomaniak-lite-1cpu-2gb-20gb) | 瑞士 | 1C 2G 20G · 500 Mbit/s | — | **¥21.41**/月 (CHF 32.4/年) |
| 14 | [FreakHosting](https://vps0.cc/providers/freakhosting) · [BVPS-2](https://vps0.cc/#overview?plan=sheet-freakhosting-bvps-2-frankfurt-2-2-50-mo) | 德国·Frankfurt | 2C 2G 50G · 10Gbps | — | **¥21.72**/月 (€2.99/月) |
| 15 | [Cherry Servers](https://vps0.cc/providers/cherryservers) · [Cloud VPS 1 (Gen 2)](https://vps0.cc/#overview?plan=social-cherryservers-899-1) | 立陶宛·Šiauliai | 1C 1G 20G · 1TB | — | **¥21.79**/月 (起€3/月) |
| 16 | [HOSTAFRICA](https://vps0.cc/providers/hostafrica) · [Linux Cloud C1](https://vps0.cc/#overview?plan=hostafrica-south-africa-c1) | 南非 | 1C 1G 20G · 不限 | — | **¥24.89**/月 (R65/月) |
| 17 | [HostDZire](https://vps0.cc/providers/hostdzire) · [IN Cloud VPS #1](https://vps0.cc/#overview?plan=sheet-hostdzire-in-cloud-vps-1-in-cloud-1-2-25-mo) | 印度·Mumbai | 1C 2G 25G · 1TB | — | **¥25.09**/月 (₹349/月) |
| 18 | [KAGOYA CLOUD VPS](https://vps0.cc/providers/kagoya) · [NVMe 2GB](https://vps0.cc/#overview?plan=kagoya-nvme-2gb) | 日本 | 2C 2G 200G | — | **¥29.8**/月 (JP¥8580/年) |
| 19 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [德国9929云 \| 2核-2G-1024M](https://vps0.cc/#overview?plan=yanhuoidc-1moeseo) | 德国 | 2C 2G 60G · 500G | AS9929 · 428ms | **¥30**/月 |
| 20 | [稳爱云](https://vps0.cc/providers/wenaiyun) · [香港CN2 GIA 弹性 [大宽带] 2区](https://vps0.cc/#overview?plan=wenaiyun-dwozge) | 香港 | 1C 1G 20G · 10-20M | CN2 GIA · CN2 | **¥30**/月 |
| 21 | [Vultr](https://vps0.cc/providers/vultr) · [vc2-1c-1gb](https://vps0.cc/#overview?plan=vultr-mex-vc2-1c-1gb) | 墨西哥·Mexico… | 1C 1G 25G · 1024 GB | — | **¥33.27**/月 ($5/月) |
| 22 | [不二云](https://vps0.cc/providers/cb2) · [ECS·日本精品.大带宽](https://vps0.cc/#overview?plan=cb2-1r5np74) | 日本 | 1C 1G 500G · 500G | — | **¥35**/月 |
| 23 | [烟火云](https://vps0.cc/providers/yanhuoidc) · [日本轻量云 \| 2核-2G-10M](https://vps0.cc/#overview?plan=yanhuoidc-at7ytw) | 日本 | 2C 2G 40G · 10M | 118ms | **¥24**/月 |
| 24 | [BackWaves](https://vps0.cc/providers/backwaves) · [TKY \| BGP \| IIJ 01](https://vps0.cc/#overview?plan=expwh-backwaves-sku-7) | 日本·东京 | 2C 2G 15G · 1000 Mbps | IIJ · BGP · 71ms | **¥33.91**/月 (起HK$39.9/月) |
| 25 | [Innova Communicat…](https://vps0.cc/providers/innovacommunications) · [1GB-1C](https://vps0.cc/#overview?plan=store-innovacommunications-66ok0r) | 全球 | 1C 1G 10G · 150mbps | — | **¥8.7**/月 (£1/月) |
| 26 | [UQIDC](https://vps0.cc/providers/uqidc) · [Platinum 8259CL](https://vps0.cc/#overview?plan=uqidc-1y45evk) | 全球 | 1C 1G 20G | — | **¥9**/月 |
| 27 | [UQIDC](https://vps0.cc/providers/uqidc) · [洛杉矶DC1-1G](https://vps0.cc/#overview?plan=uqidc-17xszd2) | 美国·洛杉矶 | 1C 1G 10G · 1TB | — | **¥10.42**/月 (起¥125/年) |
| 28 | [Hostodo](https://vps0.cc/providers/hostodo) · [EPYC-1G1C16GN](https://vps0.cc/#overview?plan=sheet-hostodo-epyc-1g1c16gn-1-1-20-yr) | 全球 | 1C 1G 20G · 3072GB | — | **¥11.09**/月 ($20/年) |
| 29 | [DediOne](https://vps0.cc/providers/dedione) · [20250927-KC-Special-20.99](https://vps0.cc/#overview?plan=store-dedione-1t0dfig) | 美国 | 2G 40G · 4TB | — | **¥11.64**/月 ($20.99/年) |
| 30 | [HostEONS](https://vps0.cc/providers/hosteons) · [Gigabit KVM VPS 1](https://vps0.cc/#overview?plan=expwh-hosteons-sku-77) | 全球 | 1C 1G 10G · 1 TB | — | **¥11.65**/月 (起$21/年) |
| 31 | [HostFactor](https://vps0.cc/providers/hostfactor) · [NVMe SSD 10 GB](https://vps0.cc/#overview?plan=sheet-hostfactor-nvme-ssd-10-gb-1-1-10-mo) | 全球 | 1C 1G 10G · 1 TB | — | **¥12.06**/月 (€1.66/月) |
| 32 | [OrangeVPS](https://vps0.cc/providers/orangevps) · [BF26-1](https://vps0.cc/#overview?plan=store-orangevps-klvsk3) | 全球 | 1C 2G 20G · 1 TB | — | **¥12.11**/月 (起$1.82/月) |
| 33 | [Caliber Node](https://vps0.cc/providers/calibernode) · [VPS 1](https://vps0.cc/#overview?plan=sheet-calibernode-vps-1-1-1-10-qtr) | 全球 | 1C 1G 10G · 1 TB | — | **¥12.64**/月 ($5.7/季) |
| 34 | [MHYIDC](https://vps0.cc/providers/mhyidc) · [TW-HKG - 512M](https://vps0.cc/#overview?plan=store-mhyidc-14t7xvz) | 香港 | 1C 0.5G 10G | 原生 IP | **¥12.99**/月 |
| 35 | [Lamhosting](https://vps0.cc/providers/lamhosting) · [HKLR-Zero](https://vps0.cc/#overview?plan=store-lamhosting-pqq8tv) | 香港 | 1C 0.5G 10G · 512G 单向 | — | **¥12.99**/月 |
| 36 | [TNAHosting](https://vps0.cc/providers/tnahosting) · [SSD KVM 2GB](https://vps0.cc/#overview?plan=sheet-tnahosting-ssd-kvm-2gb-2-2-50-yr) | 全球 | 2C 2G 50G · 20 TB | — | **¥13.31**/月 ($24/年) |
| 37 | [HostEONS](https://vps0.cc/providers/hosteons) · [RYZEN 512 MB](https://vps0.cc/#overview?plan=expwh-hosteons-sku-119) | 美国 | 1C 0.5G 10G · 500 GB | — | **¥13.31**/月 (起$24/年) |
| 38 | [DediOne](https://vps0.cc/providers/dedione) · [20260520-LAX.VPS.CN.2C2G40G-S…](https://vps0.cc/#overview?plan=store-dedione-1g705go) | 美国·洛杉矶 | 2G 40G · 200Mbps | 258ms | **¥14.41**/月 ($25.99/年) |
| 39 | [Lycheen](https://vps0.cc/providers/lycheen) · [US-SLC Lite V1 Tall](https://vps0.cc/#overview?plan=expwh-lycheen-sku-45) | 美国 | 1C 1G 10G · 1 Gbps | BGP · 309ms | **¥14.8**/月 |
| 40 | [NoSLA Cloud](https://vps0.cc/providers/noslacloud) · [洛杉矶-26冬-小杯](https://vps0.cc/#overview?plan=noslacloud-x267c7) | 美国·洛杉矶 | 1C 0.75G 7G · 300 GB | — | **¥14.92**/月 (¥179/年) |
| 41 | [RackNerd](https://vps0.cc/providers/racknerd) · [KVM · 512 MB RAM](https://vps0.cc/#overview?plan=racknerd-kvm-512mb) | 全球 | 1C 0.5G 30G · 500 GB | — | **¥14.97**/月 ($26.99/年) |
| 42 | [Bumboohost](https://vps0.cc/providers/bumboohost) · [BUMBOO#1-1](https://vps0.cc/#overview?plan=store-bumboohost-vqpogp) | 全球 | 1C 1G 20G · 200Mbps | — | **¥15.45**/月 (VND 60000/月) |
| 43 | [彩豆云](https://vps0.cc/providers/caidouyun) · [洛杉矶小弹性](https://vps0.cc/#overview?plan=caidouyun-18yzkex) | 美国·洛杉矶 | 1C 1G 60G · 100-200Mbps | — | **¥16**/月 |
| 44 | [彩豆云](https://vps0.cc/providers/caidouyun) · [洛杉矶2H2G](https://vps0.cc/#overview?plan=caidouyun-1qvfred) | 美国·洛杉矶 | 2C 2G 60G · 100Mbps | — | **¥20**/月 |
| 45 | [KAGOYA CLOUD VPS](https://vps0.cc/providers/kagoya) · [NVMe 1GB](https://vps0.cc/#overview?plan=kagoya-nvme-1gb) | 日本 | 1C 1G 100G | — | **¥21.09**/月 (JP¥6072/年) |
| 46 | [轻云互联](https://vps0.cc/providers/qingyunl) · [美国·晓](https://vps0.cc/#overview?plan=qingyunl-sku-209) | 美国·洛杉矶 | 0.5G 40G · 不限 | CN2 GIA · CN2 | **¥22**/月 |
| 47 | [LunaNode](https://vps0.cc/providers/lunanode) · [m.1s](https://vps0.cc/#overview?plan=sheet-lunanode-m-1s-toronto-1-1-15-mo) | 加拿大·Toronto | 1C 1G 15G · 1000 GB | 334ms | **¥23.29**/月 ($3.5/月) |
| 48 | [CloudCone](https://vps0.cc/providers/cloudcone) · [SSD VPS 2](https://vps0.cc/#overview?plan=cloudcone-ssd-vps-2) | 美国 | 4C 2G 60G · 7 TB | — | **¥24.4**/月 (起$44/年) |
| 49 | [Servitro](https://vps0.cc/providers/servitro) · [Virtual-1](https://vps0.cc/#overview?plan=expwh-servitro-sku-1) | 德国·法兰克福 | 1C 4G 25G · 1 TB | — | **¥24.4**/月 ($44/年) |
| 50 | [丽萨主机](https://vps0.cc/providers/lisahost) · [美国9929精品网 - 美国原生ip](https://vps0.cc/#overview?plan=lisahost-66) | 美国·洛杉矶 | 1C 1G 10G · 400GB | AS9929 · 原生 IP | **¥24.92**/月 (¥299/年) |

</details>

---

## 近期补货 / 降价

> 完整记录：[docs/daily-movers.md](./docs/daily-movers.md) · RSS：`https://raw.githubusercontent.com/e-laniakea/awesome-vps-stock/main/feed.xml`

- **特惠** · RackNerd `1 GB KVM VPS` — **¥12.19/月**（$21.99/年）· [查看](https://vps0.cc/deals?q=RackNerd)
- **特惠** · LuraHosting `VPS Starter` — **¥75.55/月**（BRL 54.4/月(首期)）· [查看](https://vps0.cc/deals?q=LuraHosting)
- **特惠** · HOSTAFRICA `Linux Cloud C1` — **¥47.71/月**（R65/月(首期)）· [查看](https://vps0.cc/deals?q=HOSTAFRICA)
- **特惠** · Zenyx `Cloud 4` — **¥34.43/月**（€3.99/月(首期)）· [查看](https://vps0.cc/deals?q=Zenyx)
- **特惠** · RackNerd `2 GB KVM VPS` — **¥19.96/月**（$35.99/年）· [查看](https://vps0.cc/deals?q=RackNerd)

---

## 厂商接入与社区

- 欢迎厂商或用户提交公开定价页 / JSON 源（已通过 Issue 接入 TovaHub、Zenyx 等官方目录）：[Submit Provider](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=submit-provider.yml)
- 投递线路或 IP 实测：[Benchmark Report](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=benchmark-report.yml) · [Discussions](https://github.com/e-laniakea/awesome-vps-stock/discussions) · [Telegram 群](https://t.me/+EPmM0bqTmSJkNDk1)

数据同步自 [vps0.cc](https://vps0.cc/)，下单前请以厂商结账页为准。
