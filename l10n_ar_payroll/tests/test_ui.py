# Copyright 2026 Vikingo Software
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo.tests import HttpCase, tagged

FORM_CHECK = """
    const waitFor = async (selector) => {
        for (let i = 0; i < 100; i++) {
            const el = document.querySelector(selector);
            if (el) {
                return el;
            }
            await new Promise((r) => setTimeout(r, 100));
        }
        throw new Error(`No se encontró ${selector}`);
    };
    (async () => {
        await waitFor(".o_form_view .o_notebook");
        const tabs = [...document.querySelectorAll(".o_notebook .nav-link")].map(
            (el) => el.textContent.trim()
        );
        for (const tab of %s) {
            if (!tabs.includes(tab)) {
                throw new Error(`Falta la pestaña ${tab}: ${tabs.join(", ")}`);
            }
        }
        console.log("test successful");
    })();
"""


@tagged("post_install", "-at_install")
class TestUi(HttpCase):
    def test_employee_form(self):
        """La ficha del empleado muestra los datos AR de la versión y del empleado."""
        employee = self.env["hr.employee"].create({"name": "Empleado UI"})
        self.browser_js(
            f"/odoo/action-hr.open_view_employee_list_my/{employee.id}",
            FORM_CHECK % '["Sueldos (AR)", "Liquidación (AR)"]',
            ready="odoo.isReady",
            login="admin",
        )

    def test_contract_template_form(self):
        template = self.env["hr.version"].create(
            {"name": "Plantilla UI", "employee_id": False}
        )
        action = self.env.ref("hr.action_hr_contract_templates", raise_if_not_found=False)
        self.assertTrue(action, "No existe la acción de plantillas de contrato")
        self.browser_js(
            f"/odoo/action-{action.id}/{template.id}",
            FORM_CHECK % '["Liquidación (AR)"]',
            ready="odoo.isReady",
            login="admin",
        )
