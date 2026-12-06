# Contributing

欢迎补充遗漏厂商、实测线路数据或改进自动化脚本。

- **提交遗漏厂商**：填写 [Submit Provider](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=submit-provider.yml) 模板并附上官方订购页链接。
- **提交实测 / 价格库存勘误**：可在 [VPS0.cc](https://vps0.cc/) 套餐详情页直接点反馈按钮，或提交 [Benchmark & IP Report](https://github.com/e-laniakea/awesome-vps-stock/issues/new?template=benchmark-report.yml)。
- **改进脚本**：修改 `scripts/` 仅使用 Python 标准库即可，本地运行以下两条命令测试：

```bash
python scripts/update_vps_lists.py
WATCH_REGION=JP WATCH_MAX_CNY=40 python scripts/watch_stock.py
```
