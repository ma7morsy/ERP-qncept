from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestQnceptRoleGroups(TransactionCase):
    def test_business_roles_imply_expected_odoo_groups(self):
        mappings = {
            "group_qncept_sales_user": ["sales_team.group_sale_salesman"],
            "group_qncept_sales_manager": ["sales_team.group_sale_manager"],
            "group_qncept_finance_user": ["account.group_account_invoice"],
            "group_qncept_finance_manager": ["account.group_account_manager"],
            "group_qncept_purchase_user": ["purchase.group_purchase_user"],
            "group_qncept_purchase_manager": ["purchase.group_purchase_manager"],
            "group_qncept_inventory_user": ["stock.group_stock_user"],
            "group_qncept_inventory_manager": ["stock.group_stock_manager"],
            "group_qncept_hr_officer": ["hr.group_hr_user", "hr_holidays.group_hr_holidays_user"],
            "group_qncept_project_manager": ["project.group_project_manager"],
        }
        system_group = self.env.ref("base.group_system")
        for role_xmlid, implied_xmlids in mappings.items():
            with self.subTest(role=role_xmlid):
                role = self.env.ref(f"qncept_erp_security.{role_xmlid}")
                expected_groups = {self.env.ref(xmlid).id for xmlid in implied_xmlids}
                self.assertTrue(expected_groups.issubset(set(role.implied_ids.ids)))
                self.assertNotIn(system_group.id, role.implied_ids.ids)

    def _create_role_user(self, login, role_xmlid):
        employee_group = self.env.ref("base.group_user")
        role = self.env.ref(f"qncept_erp_security.{role_xmlid}")
        return self.env["res.users"].with_context(no_reset_password=True).create({
            "name": login,
            "login": login,
            "email": f"{login}@example.com",
            "group_ids": [(6, 0, [employee_group.id, role.id])],
        })

    def test_purchase_user_does_not_receive_purchase_administrator_access(self):
        user = self._create_role_user("qncept-purchase-access-test", "group_qncept_purchase_user")
        self.assertTrue(user.has_group("purchase.group_purchase_user"))
        self.assertFalse(user.has_group("purchase.group_purchase_manager"))

    def test_hr_officer_does_not_receive_specialist_hr_roles(self):
        user = self._create_role_user("qncept-hr-access-test", "group_qncept_hr_officer")
        self.assertTrue(user.has_group("hr.group_hr_user"))
        self.assertTrue(user.has_group("hr_holidays.group_hr_holidays_user"))
        self.assertFalse(user.has_group("hr_attendance.group_hr_attendance_user"))
        self.assertFalse(user.has_group("hr_expense.group_hr_expense_team_approver"))
        self.assertFalse(user.has_group("hr_expense.group_hr_expense_user"))
        self.assertFalse(user.has_group("hr_recruitment.group_hr_recruitment_interviewer"))
        self.assertFalse(user.has_group("hr_recruitment.group_hr_recruitment_user"))

    def test_finance_user_can_create_customer_invoices(self):
        user = self._create_role_user("qncept-finance-access-test", "group_qncept_finance_user")
        can_create_move = self.env["account.move"].with_user(user).browse().has_access("create")
        self.assertTrue(can_create_move, "Finance User must receive Odoo's Invoicing access")

    def test_sales_user_cannot_create_accounting_entries(self):
        user = self._create_role_user("qncept-sales-access-test", "group_qncept_sales_user")
        can_create_move = self.env["account.move"].with_user(user).browse().has_access("create")
        self.assertFalse(can_create_move, "Sales User must not receive accounting entry creation access")

    def test_inventory_user_cannot_create_chart_of_accounts_records(self):
        user = self._create_role_user("qncept-inventory-access-test", "group_qncept_inventory_user")
        can_create_account = self.env["account.account"].with_user(user).browse().has_access("create")
        self.assertFalse(can_create_account, "Inventory User must not receive chart of accounts configuration access")

    def test_project_manager_cannot_create_project_outside_allowed_companies(self):
        company_a = self.env["res.company"].create({"name": "Qncept Company A"})
        company_b = self.env["res.company"].create({"name": "Qncept Company B"})
        employee_group = self.env.ref("base.group_user")
        project_manager_role = self.env.ref("qncept_erp_security.group_qncept_project_manager")
        user = self.env["res.users"].with_context(no_reset_password=True).create({
            "name": "Qncept Project Manager A",
            "login": "qncept-project-manager-company-a",
            "email": "qncept-project-manager-a@example.com",
            "company_id": company_a.id,
            "company_ids": [(6, 0, [company_a.id])],
            "group_ids": [(6, 0, [employee_group.id, project_manager_role.id])],
        })
        project_model = self.env["project.project"].with_user(user).with_context(
            allowed_company_ids=[company_a.id]
        )
        project = project_model.create({"name": "Project in Company A", "company_id": company_a.id})
        self.assertEqual(project.company_id, company_a)
        with self.assertRaises(AccessError):
            project_model.create({"name": "Unauthorized project in Company B", "company_id": company_b.id})

    def test_project_manager_cannot_read_project_outside_allowed_companies(self):
        company_a = self.env["res.company"].create({"name": "Qncept Read Company A"})
        company_b = self.env["res.company"].create({"name": "Qncept Read Company B"})
        external_project = self.env["project.project"].create({
            "name": "Private Company B Project",
            "company_id": company_b.id,
        })
        employee_group = self.env.ref("base.group_user")
        project_manager_role = self.env.ref("qncept_erp_security.group_qncept_project_manager")
        user = self.env["res.users"].with_context(no_reset_password=True).create({
            "name": "Qncept Project Reader A",
            "login": "qncept-project-reader-company-a",
            "email": "qncept-project-reader-a@example.com",
            "company_id": company_a.id,
            "company_ids": [(6, 0, [company_a.id])],
            "group_ids": [(6, 0, [employee_group.id, project_manager_role.id])],
        })
        visible_count = self.env["project.project"].with_user(user).with_context(
            allowed_company_ids=[company_a.id]
        ).search_count([("id", "=", external_project.id)])
        self.assertEqual(visible_count, 0, "Project Manager must not see projects outside allowed companies")

    def test_sales_user_cannot_discover_private_employee_fields(self):
        user = self._create_role_user("qncept-sales-hr-privacy-test", "group_qncept_sales_user")
        visible_fields = self.env["hr.employee"].with_user(user).fields_get(["private_email", "private_phone", "birthday"])
        self.assertNotIn("private_email", visible_fields)
        self.assertNotIn("private_phone", visible_fields)
        self.assertNotIn("birthday", visible_fields)

    def test_project_manager_cannot_modify_project_outside_allowed_companies(self):
        company_a = self.env["res.company"].create({"name": "Qncept Write Company A"})
        company_b = self.env["res.company"].create({"name": "Qncept Write Company B"})
        external_project = self.env["project.project"].create({
            "name": "Protected Company B Project",
            "company_id": company_b.id,
        })
        employee_group = self.env.ref("base.group_user")
        project_manager_role = self.env.ref("qncept_erp_security.group_qncept_project_manager")
        user = self.env["res.users"].with_context(no_reset_password=True).create({
            "name": "Qncept Project Writer A",
            "login": "qncept-project-writer-company-a",
            "email": "qncept-project-writer-a@example.com",
            "company_id": company_a.id,
            "company_ids": [(6, 0, [company_a.id])],
            "group_ids": [(6, 0, [employee_group.id, project_manager_role.id])],
        })
        project = self.env["project.project"].with_user(user).with_context(
            allowed_company_ids=[company_a.id]
        ).browse(external_project.id)
        with self.assertRaises(AccessError):
            project.write({"name": "Unauthorized modification"})

    def test_sales_user_cannot_read_private_employee_fields(self):
        employee = self.env["hr.employee"].create({
            "name": "Qncept Privacy Test Employee",
            "company_id": self.env.company.id,
            "private_email": "private.employee@example.com",
            "private_phone": "+201000000000",
            "birthday": "1990-01-01",
        })
        user = self._create_role_user("qncept-sales-private-read-test", "group_qncept_sales_user")
        employee_as_sales = self.env["hr.employee"].with_user(user).browse(employee.id)
        for field_name in ("private_email", "private_phone", "birthday"):
            with self.subTest(field=field_name):
                with self.assertRaises(AccessError):
                    employee_as_sales.read([field_name])

    def test_purchase_user_has_purchase_bill_model_access(self):
        user = self._create_role_user("qncept-purchase-bill-access-test", "group_qncept_purchase_user")
        can_create_move = self.env["account.move"].with_user(user).browse().has_access("create")
        self.assertTrue(can_create_move, "Purchase User needs model-level access for the standard vendor bill workflow")

    def test_hr_officer_cannot_access_employees_outside_allowed_companies(self):
        company_a = self.env["res.company"].create({"name": "Qncept HR Company A"})
        company_b = self.env["res.company"].create({"name": "Qncept HR Company B"})
        external_employee = self.env["hr.employee"].create({
            "name": "Company B Private Employee",
            "company_id": company_b.id,
        })
        user = self.env["res.users"].with_context(no_reset_password=True).create({
            "name": "Qncept HR Officer Company A",
            "login": "qncept-hr-officer-company-a",
            "email": "qncept-hr-officer-company-a@example.com",
            "company_id": company_a.id,
            "company_ids": [(6, 0, [company_a.id])],
            "group_ids": [(6, 0, [
                self.env.ref("base.group_user").id,
                self.env.ref("qncept_erp_security.group_qncept_hr_officer").id,
            ])],
        })
        Employee = self.env["hr.employee"].with_user(user).with_context(
            allowed_company_ids=[company_a.id]
        )
        self.assertEqual(
            Employee.search_count([("id", "=", external_employee.id)]),
            0,
            "HR Officer must not see employees from a disallowed company",
        )
        with self.assertRaises(AccessError):
            Employee.browse(external_employee.id).write({
                "name": "Unauthorized cross-company employee update",
            })

    def test_hr_officer_cannot_create_recruitment_applicants(self):
        user = self._create_role_user("qncept-hr-recruitment-access-test", "group_qncept_hr_officer")
        can_create_applicant = self.env["hr.applicant"].with_user(user).browse().has_access("create")
        self.assertFalse(can_create_applicant, "HR Officer must not receive recruitment officer create access")

    def test_sales_user_crm_visibility_is_owner_scoped_and_manager_sees_all(self):
        owner = self._create_role_user("qncept-crm-owner-test", "group_qncept_sales_user")
        viewer = self._create_role_user("qncept-crm-viewer-test", "group_qncept_sales_user")
        manager = self._create_role_user("qncept-crm-manager-test", "group_qncept_sales_manager")
        lead = self.env["crm.lead"].create({
            "name": "Private lead owned by another salesperson",
            "type": "lead",
            "user_id": owner.id,
            "company_id": self.env.company.id,
        })
        opportunity = self.env["crm.lead"].create({
            "name": "Private opportunity owned by another salesperson",
            "type": "opportunity",
            "user_id": owner.id,
            "company_id": self.env.company.id,
        })
        unassigned = self.env["crm.lead"].create({
            "name": "Unassigned CRM record",
            "type": "lead",
            "user_id": False,
            "company_id": self.env.company.id,
        })
        crm_as_viewer = self.env["crm.lead"].with_user(viewer)
        self.assertEqual(crm_as_viewer.search_count([("id", "=", lead.id)]), 0)
        self.assertEqual(crm_as_viewer.search_count([("id", "=", opportunity.id)]), 0)
        self.assertEqual(crm_as_viewer.search_count([("id", "=", unassigned.id)]), 1)
        crm_as_manager = self.env["crm.lead"].with_user(manager)
        self.assertEqual(crm_as_manager.search_count([("id", "=", lead.id)]), 1)
        self.assertEqual(crm_as_manager.search_count([("id", "=", opportunity.id)]), 1)

    def test_sales_user_cannot_modify_another_salespersons_crm_record(self):
        owner = self._create_role_user("qncept-crm-write-owner-test", "group_qncept_sales_user")
        viewer = self._create_role_user("qncept-crm-write-viewer-test", "group_qncept_sales_user")
        lead = self.env["crm.lead"].create({
            "name": "CRM record protected by owner rule",
            "type": "lead",
            "user_id": owner.id,
            "company_id": self.env.company.id,
        })
        lead_as_viewer = self.env["crm.lead"].with_user(viewer).browse(lead.id)
        with self.assertRaises(AccessError):
            lead_as_viewer.write({"name": "Unauthorized CRM update"})

    def test_sales_user_sales_order_visibility_is_owner_scoped_and_manager_sees_all(self):
        owner = self._create_role_user("qncept-order-owner-test", "group_qncept_sales_user")
        viewer = self._create_role_user("qncept-order-viewer-test", "group_qncept_sales_user")
        manager = self._create_role_user("qncept-order-manager-test", "group_qncept_sales_manager")
        partner = self.env["res.partner"].create({"name": "Qncept Sales Scope Test Customer"})
        order = self.env["sale.order"].create({
            "partner_id": partner.id,
            "user_id": owner.id,
            "company_id": self.env.company.id,
        })
        orders_as_viewer = self.env["sale.order"].with_user(viewer)
        self.assertEqual(orders_as_viewer.search_count([("id", "=", order.id)]), 0)
        orders_as_manager = self.env["sale.order"].with_user(manager)
        self.assertEqual(orders_as_manager.search_count([("id", "=", order.id)]), 1)

    def test_sales_user_cannot_modify_another_salespersons_order(self):
        owner = self._create_role_user("qncept-order-write-owner-test", "group_qncept_sales_user")
        viewer = self._create_role_user("qncept-order-write-viewer-test", "group_qncept_sales_user")
        partner = self.env["res.partner"].create({"name": "Qncept Sales Order Write Test Customer"})
        order = self.env["sale.order"].create({
            "partner_id": partner.id,
            "user_id": owner.id,
            "company_id": self.env.company.id,
        })
        order_as_viewer = self.env["sale.order"].with_user(viewer).browse(order.id)
        with self.assertRaises(AccessError):
            order_as_viewer.write({"client_order_ref": "unauthorized"})

    def test_sales_team_membership_does_not_expand_own_document_visibility(self):
        owner = self._create_role_user("qncept-team-owner-test", "group_qncept_sales_user")
        teammate = self._create_role_user("qncept-team-viewer-test", "group_qncept_sales_user")
        team = self.env["crm.team"].create({
            "name": "Qncept Shared Sales Team",
            "user_id": owner.id,
            "member_ids": [(6, 0, [owner.id, teammate.id])],
        })
        lead = self.env["crm.lead"].create({
            "name": "Teammate-owned lead",
            "type": "lead",
            "user_id": owner.id,
            "team_id": team.id,
            "company_id": self.env.company.id,
        })
        partner = self.env["res.partner"].create({"name": "Qncept Team Order Customer"})
        order = self.env["sale.order"].create({
            "partner_id": partner.id,
            "user_id": owner.id,
            "team_id": team.id,
            "company_id": self.env.company.id,
        })
        crm_as_teammate = self.env["crm.lead"].with_user(teammate)
        orders_as_teammate = self.env["sale.order"].with_user(teammate)
        self.assertEqual(
            crm_as_teammate.search_count([("id", "=", lead.id)]),
            0,
            "Shared sales-team membership must not expose another user's assigned CRM record",
        )
        self.assertEqual(
            orders_as_teammate.search_count([("id", "=", order.id)]),
            0,
            "Shared sales-team membership must not expose another user's assigned sales order",
        )

    def test_sales_manager_cannot_see_crm_or_sales_orders_outside_allowed_companies(self):
        company_a = self.env["res.company"].create({"name": "Qncept Sales Company A"})
        company_b = self.env["res.company"].create({"name": "Qncept Sales Company B"})
        external_lead = self.env["crm.lead"].create({
            "name": "Company B CRM lead",
            "type": "lead",
            "user_id": self.env.user.id,
            "company_id": company_b.id,
        })
        partner = self.env["res.partner"].create({"name": "Qncept Company B Customer"})
        external_order = self.env["sale.order"].create({
            "partner_id": partner.id,
            "user_id": self.env.user.id,
            "company_id": company_b.id,
        })
        employee_group = self.env.ref("base.group_user")
        sales_manager_role = self.env.ref("qncept_erp_security.group_qncept_sales_manager")
        manager = self.env["res.users"].with_context(no_reset_password=True).create({
            "name": "Qncept Sales Manager Company A",
            "login": "qncept-sales-manager-company-a",
            "email": "qncept-sales-manager-company-a@example.com",
            "company_id": company_a.id,
            "company_ids": [(6, 0, [company_a.id])],
            "group_ids": [(6, 0, [employee_group.id, sales_manager_role.id])],
        })
        crm = self.env["crm.lead"].with_user(manager).with_context(allowed_company_ids=[company_a.id])
        orders = self.env["sale.order"].with_user(manager).with_context(allowed_company_ids=[company_a.id])
        self.assertEqual(crm.search_count([("id", "=", external_lead.id)]), 0)
        self.assertEqual(orders.search_count([("id", "=", external_order.id)]), 0)

    def test_sales_manager_cannot_modify_sales_order_outside_allowed_companies(self):
        company_a = self.env["res.company"].create({"name": "Qncept Sales Write Company A"})
        company_b = self.env["res.company"].create({"name": "Qncept Sales Write Company B"})
        partner = self.env["res.partner"].create({"name": "Qncept External Sales Customer"})
        external_order = self.env["sale.order"].create({
            "partner_id": partner.id,
            "user_id": self.env.user.id,
            "company_id": company_b.id,
        })
        employee_group = self.env.ref("base.group_user")
        sales_manager_role = self.env.ref("qncept_erp_security.group_qncept_sales_manager")
        manager = self.env["res.users"].with_context(no_reset_password=True).create({
            "name": "Qncept Sales Writer Company A",
            "login": "qncept-sales-writer-company-a",
            "email": "qncept-sales-writer-company-a@example.com",
            "company_id": company_a.id,
            "company_ids": [(6, 0, [company_a.id])],
            "group_ids": [(6, 0, [employee_group.id, sales_manager_role.id])],
        })
        order = self.env["sale.order"].with_user(manager).with_context(
            allowed_company_ids=[company_a.id]
        ).browse(external_order.id)
        with self.assertRaises(AccessError):
            order.write({"client_order_ref": "unauthorized cross-company write"})

    def test_purchase_roles_cannot_access_purchase_orders_outside_allowed_companies(self):
        company_a = self.env["res.company"].create({"name": "Qncept Purchase Company A"})
        company_b = self.env["res.company"].create({"name": "Qncept Purchase Company B"})
        vendor = self.env["res.partner"].create({"name": "Qncept External Vendor"})
        external_order = self.env["purchase.order"].create({
            "partner_id": vendor.id,
            "company_id": company_b.id,
        })
        employee_group = self.env.ref("base.group_user")
        for role_xmlid, login in (
            ("group_qncept_purchase_user", "qncept-purchase-user-company-a"),
            ("group_qncept_purchase_manager", "qncept-purchase-manager-company-a"),
        ):
            with self.subTest(role=role_xmlid):
                role = self.env.ref(f"qncept_erp_security.{role_xmlid}")
                user = self.env["res.users"].with_context(no_reset_password=True).create({
                    "name": login,
                    "login": login,
                    "email": f"{login}@example.com",
                    "company_id": company_a.id,
                    "company_ids": [(6, 0, [company_a.id])],
                    "group_ids": [(6, 0, [employee_group.id, role.id])],
                })
                PurchaseOrder = self.env["purchase.order"].with_user(user).with_context(
                    allowed_company_ids=[company_a.id]
                )
                self.assertEqual(PurchaseOrder.search_count([("id", "=", external_order.id)]), 0)
                with self.assertRaises(AccessError):
                    PurchaseOrder.browse(external_order.id).write({
                        "origin": "unauthorized cross-company update",
                    })

    def test_finance_roles_cannot_access_account_moves_outside_allowed_companies(self):
        company_a = self.env["res.company"].create({"name": "Qncept Finance Company A"})
        company_b = self.env["res.company"].create({"name": "Qncept Finance Company B"})
        partner = self.env["res.partner"].create({"name": "Qncept External Finance Customer"})
        journal = self.env["account.journal"].create({
            "name": "Qncept Company B Sales",
            "code": "QCBSA",
            "type": "sale",
            "company_id": company_b.id,
        })
        external_invoice = self.env["account.move"].create({
            "move_type": "out_invoice",
            "partner_id": partner.id,
            "company_id": company_b.id,
            "journal_id": journal.id,
        })
        employee_group = self.env.ref("base.group_user")
        for role_xmlid, login in (
            ("group_qncept_finance_user", "qncept-finance-user-company-a"),
            ("group_qncept_finance_manager", "qncept-finance-manager-company-a"),
        ):
            with self.subTest(role=role_xmlid):
                role = self.env.ref(f"qncept_erp_security.{role_xmlid}")
                user = self.env["res.users"].with_context(no_reset_password=True).create({
                    "name": login,
                    "login": login,
                    "email": f"{login}@example.com",
                    "company_id": company_a.id,
                    "company_ids": [(6, 0, [company_a.id])],
                    "group_ids": [(6, 0, [employee_group.id, role.id])],
                })
                Move = self.env["account.move"].with_user(user).with_context(
                    allowed_company_ids=[company_a.id]
                )
                self.assertEqual(
                    Move.search_count([("id", "=", external_invoice.id)]),
                    0,
                    "Finance roles must not see journal entries from a disallowed company",
                )
                with self.assertRaises(AccessError):
                    Move.browse(external_invoice.id).write({
                        "ref": "unauthorized cross-company update",
                    })


    def test_inventory_roles_cannot_access_stock_pickings_outside_allowed_companies(self):
        company_a = self.env["res.company"].create({"name": "Qncept Inventory Company A"})
        company_b = self.env["res.company"].create({"name": "Qncept Inventory Company B"})
        warehouse_b = self.env["stock.warehouse"].with_company(company_b).create({
            "name": "Qncept Company B Warehouse",
            "code": "QCB",
            "company_id": company_b.id,
        })
        external_picking = self.env["stock.picking"].create({
            "picking_type_id": warehouse_b.out_type_id.id,
            "location_id": warehouse_b.lot_stock_id.id,
            "location_dest_id": warehouse_b.wh_output_stock_loc_id.id,
            "company_id": company_b.id,
        })
        employee_group = self.env.ref("base.group_user")
        for role_xmlid, login in (
            ("group_qncept_inventory_user", "qncept-inventory-user-company-a"),
            ("group_qncept_inventory_manager", "qncept-inventory-manager-company-a"),
        ):
            with self.subTest(role=role_xmlid):
                role = self.env.ref(f"qncept_erp_security.{role_xmlid}")
                user = self.env["res.users"].with_context(no_reset_password=True).create({
                    "name": login,
                    "login": login,
                    "email": f"{login}@example.com",
                    "company_id": company_a.id,
                    "company_ids": [(6, 0, [company_a.id])],
                    "group_ids": [(6, 0, [employee_group.id, role.id])],
                })
                Picking = self.env["stock.picking"].with_user(user).with_context(
                    allowed_company_ids=[company_a.id]
                )
                self.assertEqual(
                    Picking.search_count([("id", "=", external_picking.id)]),
                    0,
                    "Inventory roles must not see stock pickings from a disallowed company",
                )
                with self.assertRaises(AccessError):
                    Picking.browse(external_picking.id).write({
                        "origin": "unauthorized cross-company stock update",
                    })
