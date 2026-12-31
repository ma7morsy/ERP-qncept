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

    def test_sales_roles_keep_own_documents_vs_all_documents_boundary(self):
        sales_user = self._create_role_user("qncept-sales-own-documents-test", "group_qncept_sales_user")
        sales_manager = self._create_role_user("qncept-sales-manager-all-documents-test", "group_qncept_sales_manager")

        self.assertTrue(sales_user.has_group("sales_team.group_sale_salesman"))
        self.assertFalse(sales_user.has_group("sales_team.group_sale_salesman_all_leads"))
        self.assertTrue(sales_manager.has_group("sales_team.group_sale_salesman_all_leads"))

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
        with self.assertRaises(AccessError):
            employee_as_sales.read(["private_email"])
        with self.assertRaises(AccessError):
            employee_as_sales.read(["private_phone"])
        with self.assertRaises(AccessError):
            employee_as_sales.read(["birthday"])

    def test_purchase_user_has_purchase_bill_model_access(self):
        user = self._create_role_user("qncept-purchase-bill-access-test", "group_qncept_purchase_user")
        can_create_move = self.env["account.move"].with_user(user).browse().has_access("create")
        self.assertTrue(can_create_move, "Purchase User needs model-level access for the standard vendor bill workflow")

    def test_hr_officer_cannot_create_recruitment_applicants(self):
        user = self._create_role_user("qncept-hr-recruitment-access-test", "group_qncept_hr_officer")
        can_create_applicant = self.env["hr.applicant"].with_user(user).browse().has_access("create")
        self.assertFalse(can_create_applicant, "HR Officer must not receive recruitment officer create access")
