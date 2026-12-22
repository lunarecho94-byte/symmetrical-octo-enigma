#!/bin/sh
# Запуск: міст McRich у фоні (з автоперезапуском) + Caddy на передньому плані.
( while true; do python3 /app/crm/mcrich_bridge.py; echo "mcrich bridge stopped, restart in 5s"; sleep 5; done ) &
exec caddy run --config /etc/caddy/Caddyfile --adapter caddyfile
