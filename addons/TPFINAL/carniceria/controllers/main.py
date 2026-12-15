from odoo import http
from odoo.http import request


class CarniceriaWeb(http.Controller):

    # Pagina publica: cualquiera puede entrar a /carniceria/precios sin login
    @http.route('/carniceria/precios', type='http', auth='public')
    def lista_precios(self, **kwargs):
        # sudo(): el visitante no tiene permisos sobre los articulos.
        # Lo usamos SOLO para leer, y solo los articulos publicados.
        articulos = request.env['carniceria.articulo'].sudo().search(
            [('publicado', '=', True)],
            order='categoria, descripcion',
        )

        # Las selecciones guardan una clave ('carne'); esto da el texto visible ('Carne')
        categorias = dict(articulos._fields['categoria'].selection)
        ivas = dict(articulos._fields['iva'].selection)

        # A la plantilla le pasamos solo estos 4 datos, no el articulo completo
        filas = [
            {
                'descripcion': articulo.descripcion,
                'categoria': categorias[articulo.categoria],
                'precio': '%.2f' % articulo.precio,
                'iva': ivas[articulo.iva],
            }
            for articulo in articulos
        ]
        return request.render('carniceria.pagina_precios', {'filas': filas})
