FROM odoo:20.0

USER root
COPY --chown=odoo:odoo custom-addons/ /mnt/extra-addons/
COPY config/odoo.conf /etc/odoo/odoo.conf
USER odoo

CMD ["odoo", "--config=/etc/odoo/odoo.conf", "--addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons"]
