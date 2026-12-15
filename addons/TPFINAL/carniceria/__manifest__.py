{
    'name': 'Carniceria',
    'version': '1.0',
    'summary': 'Ventas de una carniceria: articulos, clientes, ventas y lista de precios web',
    'license': 'LGPL-3',
    # base: trae res.partner (los contactos) / web: plantillas / mail: historial de cambios
    'depends': ['base', 'web', 'mail'],
    # El orden importa: primero los grupos, despues los permisos que los usan,
    # y el menu al final porque usa las acciones definidas en las vistas
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/articulo_views.xml',
        'views/cliente_views.xml',
        'views/venta_views.xml',
        'views/templates.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
}
