FROM odoo:20.0

USER root
COPY --chown=odoo:odoo custom-addons/ /mnt/extra-addons/
COPY config/odoo.conf /etc/odoo/odoo.conf
USER odoo

# Install the complete Qncept application bundle once, then run Odoo against Neon.
CMD ["sh", "-c", "odoo --config=/etc/odoo/odoo.conf --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons --db_host=\"$DB_HOST\" --db_port=\"${DB_PORT:-5432}\" --db_user=\"$DB_USER\" --db_password=\"$DB_PASSWORD\" --db_sslmode=require --database=\"$DB_NAME\" --init=qncept_erp_suite --max-cron-threads=0 --stop-after-init && exec odoo --config=/etc/odoo/odoo.conf --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons --db_host=\"$DB_HOST\" --db_port=\"${DB_PORT:-5432}\" --db_user=\"$DB_USER\" --db_password=\"$DB_PASSWORD\" --db_sslmode=require --database=\"$DB_NAME\" --max-cron-threads=1 --workers=0 --http-interface=0.0.0.0 --http-port=\"${PORT:-10000}\"]
