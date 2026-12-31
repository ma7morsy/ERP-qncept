/** @odoo-module **/

import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class QnceptOperationsDashboard extends Component {
    static template = "qncept_erp_dashboard.OperationsDashboard";

    setup() {
        this.orm = useService("orm");
        this.state = useState({ loading: true, metrics: [], error: false });
        onWillStart(() => this.loadMetrics());
    }

    async loadMetrics() {
        this.state.loading = true;
        this.state.error = false;
        const definitions = [
            { label: "Open Opportunities", model: "crm.lead", domain: [["type", "=", "opportunity"], ["active", "=", true]] },
            { label: "Sales Orders", model: "sale.order", domain: [["state", "in", ["sale", "done"]]] },
            { label: "Purchase Orders", model: "purchase.order", domain: [["state", "in", ["purchase", "done"]]] },
            { label: "Unarchived Tasks", model: "project.task", domain: [["active", "=", true]] },
            { label: "Employees", model: "hr.employee", domain: [["active", "=", true]] },
        ];
        try {
            const results = await Promise.all(definitions.map(async (item) => {
                try {
                    const value = await this.orm.searchCount(item.model, item.domain);
                    return { label: item.label, value: value.toLocaleString(), available: true };
                } catch {
                    return { label: item.label, value: "—", available: false };
                }
            }));
            this.state.metrics = results;
            this.state.error = results.every((item) => !item.available);
        } finally {
            this.state.loading = false;
        }
    }
}

registry.category("actions").add("qncept_erp_dashboard.operations", QnceptOperationsDashboard);
