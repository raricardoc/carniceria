from odoo import fields, models


# HERENCIA DE MODELO: _inherit sin _name no crea una tabla nueva,
# agrega campos a res.partner (los contactos de Odoo).
# Por que: los contactos ya traen nombre, telefono, email, direccion, etc.
class Cliente(models.Model):
    _inherit = 'res.partner'

    dni = fields.Char(string='DNI')
    condicion_iva = fields.Selection(
        [
            ('consumidor_final', 'Consumidor Final'),
            ('responsable_inscripto', 'Responsable Inscripto'),
            ('otros', 'Otros'),
        ],
        string='Condición frente al IVA',
    )
