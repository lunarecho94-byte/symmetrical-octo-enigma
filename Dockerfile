FROM caddy:2-alpine
# python3 — для crm/mcrich_bridge.py (передача замовлень у McRich, лише стандартна бібліотека)
RUN apk add --no-cache python3
COPY Caddyfile /etc/caddy/Caddyfile
COPY crm /app/crm
COPY . /srv
RUN rm -rf /srv/Caddyfile /srv/Dockerfile /srv/.dockerignore /srv/vercel.json /srv/crm
# Міст McRich працює поруч із Caddy; якщо він упаде — перезапускається, а сайт працює далі.
CMD ["sh", "/app/crm/start.sh"]
