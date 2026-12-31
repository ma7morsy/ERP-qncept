FROM odoo:20.0

USER root
COPY --chown=odoo:odoo custom-addons/ /mnt/extra-addons/
COPY config/odoo.conf /etc/odoo/odoo.conf
USER odoo

# Initialize the dedicated ERP database on first boot, then run Odoo normally.
# Credentials and the database name are supplied by Render environment variables.
CMD ["sh", "-c", "odoo --config=/etc/odoo/odoo.conf --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons --db_host=\"$DB_HOST\" --db_port=\"${DB_PORT:-5432}\" --db_user=\"$DB_USER\" --db_password=\"$DB_PASSWORD\" --db_sslmode=require --database=\"$DB_NAME\" --init=base --stop-after-init && exec odoo --config=/etc/odoo/odoo.conf --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons --db_host=\"$DB_HOST\" --db_port=\"${DB_PORT:-5432}\" --db_user=\"$DB_USER\" --db_password=\"$DB_PASSWORD\" --db_sslmode=require --database=\"$DB_NAME\" --http-interface=0.0.0.0 --http-port=\"${PORT:-10000}\""]
