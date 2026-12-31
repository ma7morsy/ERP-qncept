from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestQnceptRoleGroups(TransactionCase):
    def test_business_roles_imply_expected_odoo_groups(self):
        mappings = {
            "group_qncept_sales_user": ["sales_team.group_sale_salesman"],
            "group_qncept_sales_manager": ["sales_team.group_sale_manager"],
            "group_qncept_finance_user": ["account.group_account_user"],
            "group_qncept_finance_manager": ["account.group_account_manager"],
            "group_qncept_purchase_user": ["purchase.group_purchase_user"],
            "group_qncept_purchase_manager": ["purchase.group_purchase_manager"],
            "group_qncept_inventory_user": ["stock.group_stock_user"],
            "group_qncept_inventory_manager": ["stock.group_stock_manager"],
            "group_qncept_hr_officer": [
                "hr.group_hr_user",
                "hr_holidays.group_hr_holidays_user",
            ],
            "group_qncept_project_manager": ["project.group_project_manager"],
        }
        system_group = self.env.ref("base.group_system")

        for role_xmlid, implied_xmlids in mappings.items():
            with self.subTest(role=role_xmlid):
                role = self.env.ref(f"qncept_erp_security.{role_xmlid}")
                expected_groups = {
                    self.env.ref(xmlid).id for xmlid in implied_xmlids
                }
                self.assertTrue(role, f"Missing Qncept role: {role_xmlid}")
                actual_groups = set(role.implied_ids.ids)
                self.assertTrue(
                    expected_groups.issubset(actual_groups),
                    f"Missing expected implied groups for {role_xmlid}",
                )
                self.assertNotIn(
                    system_group.id,
                    role.implied_ids.ids,
                    f"{role_xmlid} must not grant System Administrator",
                )
