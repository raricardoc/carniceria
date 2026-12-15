from odoo import fields, models


# Modelo NUEVO (_name): Odoo crea la tabla carniceria_articulo.
# El campo "id" autoincremental lo agrega Odoo solo, no hay que declararlo.
class Articulo(models.Model):
    _name = 'carniceria.articulo'
    _description = 'Articulo de la carniceria'
    # Odoo muestra el campo "name" como nombre del registro.
    # Como aca no existe, le decimos que use "descripcion".
    _rec_name = 'descripcion'

    descripcion = fields.Char(string='Descripción', required=True)
    # Selection: lista fija de pares (valor guardado, texto visible)
    categoria = fields.Selection(
        [('fiambre', 'Fiambre'), ('carne', 'Carne'), ('otros', 'Otros')],
        string='Categoría',
        required=True,
        default='carne',
    )
    iva = fields.Selection(
        [('0', '0%'), ('10.5', '10.5%'), ('21', '21%')],
        string='IVA',
        required=True,
        default='21',
    )
    # digits=(10, 2): hasta 10 cifras en total, 2 de ellas decimales
    precio = fields.Float(string='Precio', digits=(10, 2), required=True)
    # Si esta tildado, el articulo aparece en la lista de precios web
    publicado = fields.Boolean(string='Publicado en la web')
