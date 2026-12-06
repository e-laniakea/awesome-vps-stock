#!/usr/bin/env bash
set -euo pipefail

# One-line VPS0.cc IP / Domain / ASN Purity Checker
# Usage:
#   bash vps0-ip-check.sh                 # check current exit IP
#   bash vps0-ip-check.sh 1.1.1.1         # check specific IP, domain, or ASN
#   bash vps0-ip-check.sh 1.1.1.1 --md    # output Markdown summary table
#   bash vps0-ip-check.sh 1.1.1.1 --json  # output raw JSON

TARGET=""
FORMAT="text"

for arg in "$@"; do
  case "$arg" in
    --md|--markdown) FORMAT="md" ;;
    --json) FORMAT="json" ;;
    -h|--help)
      echo "Usage: vps0-ip-check.sh [IP|domain|ASN] [--md|--json]"
      exit 0
      ;;
    *)
      if [ -z "$TARGET" ]; then
        TARGET="$arg"
      fi
      ;;
  esac
done

TARGET="${TARGET:-me}"

PY_BIN=""
if command -v python3 >/dev/null 2>&1 && python3 --version >/dev/null 2>&1; then
  PY_BIN="python3"
elif command -v python >/dev/null 2>&1 && python --version >/dev/null 2>&1; then
  PY_BIN="python"
fi

if [ -n "$PY_BIN" ]; then
  ENC_TARGET="$("$PY_BIN" -c 'import sys,urllib.parse; print(urllib.parse.quote(sys.argv[1]))' "$TARGET")"
else
  ENC_TARGET="$TARGET"
fi

ENDPOINT="https://vps0.cc/api/ip-check?q=${ENC_TARGET}"
RAW_JSON="$(curl -fsSL -H "Accept: application/json" -A "vps0-ip-check-cli/1.1" "$ENDPOINT")"

if [ "$FORMAT" = "json" ]; then
  printf '%s\n' "$RAW_JSON"
  exit 0
fi

if [ -n "$PY_BIN" ]; then
  RAW_JSON="$RAW_JSON" FORMAT="$FORMAT" "$PY_BIN" - <<'PY'
import json, os, urllib.parse

d = json.loads(os.environ["RAW_JSON"])
fmt = os.environ.get("FORMAT", "text")
ip = d.get("ip") or "—"
geo = d.get("geo") or {}
net = d.get("network") or {}
acc = d.get("access") or {}
ai = d.get("aiEligibility") or {}
hits = (d.get("assessment") or {}).get("hits") or []
asns = ", ".join(net.get("asns") or []) or "—"
loc = " · ".join([x for x in (geo.get("country"), geo.get("region"), geo.get("city")) if x]) or "—"
org = net.get("brand") or net.get("owner") or "—"
risk = d.get("score")
grade = d.get("grade") or "—"
origin = d.get("originKind") or "—"
kind = acc.get("kind") or "—"
rbl_txt = ", ".join(hits) if hits else "Clean (0 hits)"
report_url = f"https://vps0.cc/ipcheck?ip={urllib.parse.quote(str(ip))}"

if fmt == "md":
    print("| 项目 | 结果 |")
    print("| :--- | :--- |")
    print(f"| IP | `{ip}` (IPv{d.get('family', 4)}) |")
    print(f"| 位置 | {loc} |")
    print(f"| ASN / 归属 | {asns} · {org} |")
    print(f"| 风险评分 | **{risk}/100** ({grade}) |")
    print(f"| 属性 / 类型 | {origin} · {kind} |")
    print(f"| 黑名单 | {rbl_txt} |")
    print(f"| 详细报告 | [{report_url}]({report_url}) |")
else:
    print("=== VPS0.cc IP Purity Report ===")
    print(f"IP / Family   : {ip} (IPv{d.get('family', 4)})")
    print(f"Location      : {loc}")
    print(f"ASN / Org     : {asns} | {org}")
    print(f"Risk Score    : {risk}/100 ({grade})")
    print(f"Origin / Type : {origin} | {kind}")
    print(f"Blocklists    : {rbl_txt}")
    if ai.get("claude") is not None or ai.get("openai") is not None:
        print(f"AI Region     : Claude={ai.get('claude')}, OpenAI={ai.get('openai')}")
    print(f"Report URL    : {report_url}")
PY
elif command -v jq >/dev/null 2>&1; then
  printf '%s\n' "$RAW_JSON" | jq '{ip, score, grade, originKind, access: .access.kind, geo, asns: .network.asns, org: .network.brand, hits: .assessment.hits}'
  IP_VAL="$(printf '%s\n' "$RAW_JSON" | jq -r '.ip // empty')"
  echo "Report URL: https://vps0.cc/ipcheck?ip=${IP_VAL}"
else
  printf '%s\n' "$RAW_JSON"
fi
