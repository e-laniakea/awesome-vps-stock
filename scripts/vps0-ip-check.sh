#!/usr/bin/env bash
set -euo pipefail

# Quick CLI wrapper for the public VPS0.cc IP / Domain / ASN Purity Intelligence API
# Usage:
#   bash scripts/vps0-ip-check.sh           # check your current exit IP
#   bash scripts/vps0-ip-check.sh 1.1.1.1   # check a specific IP / domain / ASN

TARGET="${1:-me}"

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
RAW_JSON="$(curl -fsSL -H "Accept: application/json" -A "vps0-ip-check-cli/1.0" "$ENDPOINT")"

if [ -n "$PY_BIN" ]; then
  RAW_JSON="$RAW_JSON" "$PY_BIN" - <<'PY'
import json, os, urllib.parse

d = json.loads(os.environ["RAW_JSON"])
ip = d.get("ip") or "—"
geo = d.get("geo") or {}
net = d.get("network") or {}
acc = d.get("access") or {}
ai = d.get("aiEligibility") or {}
hits = (d.get("assessment") or {}).get("hits") or []
asns = ", ".join(net.get("asns") or []) or "—"
loc = " · ".join([x for x in (geo.get("country"), geo.get("region"), geo.get("city")) if x]) or "—"
risk = d.get("score")
grade = d.get("grade") or "—"
origin = d.get("originKind") or "—"
kind = acc.get("kind") or "—"
claude_ok = ai.get("claude")
openai_ok = ai.get("openai")

print("=== VPS0.cc IP Purity Report ===")
print(f"IP / Family   : {ip} (IPv{d.get('family', 4)})")
print(f"Location      : {loc}")
print(f"ASN / Org     : {asns} | {net.get('brand') or net.get('owner') or '—'}")
print(f"Risk Score    : {risk}/100 ({grade})")
print(f"Origin / Type : {origin} | {kind}")
print(f"Blocklists    : {', '.join(hits) if hits else 'Clean (0 hits)'}")
if claude_ok is not None or openai_ok is not None:
    print(f"AI Region     : Claude={claude_ok}, OpenAI={openai_ok}")
print(f"Full Report   : https://vps0.cc/ipcheck?ip={urllib.parse.quote(str(ip))}")
PY
elif command -v jq >/dev/null 2>&1; then
  printf '%s\n' "$RAW_JSON" | jq '{ip, score, grade, originKind, access: .access.kind, geo, asns: .network.asns, org: .network.brand, hits: .assessment.hits, ai: .aiEligibility}'
  IP_VAL="$(printf '%s\n' "$RAW_JSON" | jq -r '.ip // empty')"
  echo "Full Report: https://vps0.cc/ipcheck?ip=${IP_VAL}"
else
  printf '%s\n' "$RAW_JSON"
fi
