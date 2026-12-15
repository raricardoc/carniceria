from odoo import api, fields, models


# Cabecera de la venta: los datos que aparecen una sola vez
class Venta(models.Model):
    _name = 'carniceria.venta'
    _description = 'Venta de la carniceria'
    # HERENCIA: mail.thread agrega el historial de cambios (el chatter).
    # Los campos con tracking=True quedan registrados ahi cuando cambian.
    _inherit = ['mail.thread']
    _order = 'id desc'

    # Numero de serie fijo. Para usar otro, cambiar el default.
    numero_serie = fields.Char(string='Número de serie', default='0001', readonly=True, required=True)
    # Se completa solo al guardar (ver create). copy=False: al duplicar no se repite.
    numero_venta = fields.Char(string='Número de venta', readonly=True, copy=False)
    fecha = fields.Date(string='Fecha', default=fields.Date.context_today, readonly=True, copy=False)
    # Many2one: muchas ventas pueden ser de un mismo cliente
    cliente_id = fields.Many2one(
        'res.partner', string='Cliente', required=True, ondelete='restrict', tracking=True,
    )
    # One2many: una venta tiene muchas lineas. Es una RELACION, no herencia:
    # la venta no "es" una linea, la venta "tiene" lineas.
    linea_ids = fields.One2many('carniceria.venta.linea', 'venta_id', string='Líneas', copy=True)
    total = fields.Float(
        string='Total', digits=(10, 2), compute='_compute_total', store=True, tracking=True,
    )

    # Se recalcula cada vez que cambia el subtotal de alguna linea
    @api.depends('linea_ids.subtotal')
    def _compute_total(self):
        for venta in self:
            venta.total = sum(venta.linea_ids.mapped('subtotal'))

    # Nombre con el que Odoo muestra la venta, ej: 0001-00000001
    @api.depends('numero_serie', 'numero_venta')
    def _compute_display_name(self):
        for venta in self:
            venta.display_name = f'{venta.numero_serie}-{venta.numero_venta or "Nueva"}'

    # create se ejecuta al guardar una venta nueva:
    # pedimos el proximo numero a la secuencia (definida en venta_views.xml)
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals['numero_venta'] = self.env['ir.sequence'].next_by_code('carniceria.venta')
        return super().create(vals_list)


# Detalle de la venta: un renglon por cada articulo vendido
class VentaLinea(models.Model):
    _name = 'carniceria.venta.linea'
    _description = 'Linea de venta de la carniceria'

    # ondelete='cascade': si se borra la venta, se borran sus lineas
    venta_id = fields.Many2one('carniceria.venta', string='Venta', required=True, ondelete='cascade')
    # ondelete='restrict': no deja borrar un articulo que ya fue vendido
    articulo_id = fields.Many2one(
        'carniceria.articulo', string='Artículo', required=True, ondelete='restrict',
    )
    # 3 decimales para poder vender por kilo, ej: 1.250 kg
    cantidad = fields.Float(string='Cantidad', digits=(10, 3), required=True, default=1)
    # store=True: el precio queda guardado en la linea
    precio_unitario = fields.Float(
        string='Precio unitario', digits=(10, 2), compute='_compute_precio_unitario', store=True,
    )
    subtotal = fields.Float(
        string='Subtotal', digits=(10, 2), compute='_compute_subtotal', store=True,
    )

    # Depende SOLO de articulo_id, a proposito NO de articulo_id.precio:
    # asi, si despues cambia el precio del articulo, las ventas viejas no cambian.
    @api.depends('articulo_id')
    def _compute_precio_unitario(self):
        for linea in self:
            linea.precio_unitario = linea.articulo_id.precio

    @api.depends('cantidad', 'precio_unitario')
    def _compute_subtotal(self):
        for linea in self:
            linea.subtotal = linea.cantidad * linea.precio_unitario
