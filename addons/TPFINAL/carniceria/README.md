# Carnicería

## ¿Qué hace el sistema?

Es un sistema de ventas para una carnicería, hecho como módulo de Odoo 18.

El vendedor elige un cliente, agrega los artículos que lleva y la cantidad de cada uno (por ejemplo, 1,5 kg de asado). El sistema busca los precios, calcula el total y guarda la venta con su número y fecha.

Además, permite:

- cargar artículos con su precio, categoría e IVA
- cargar clientes con DNI y condición frente al IVA
- publicar una lista de precios en la web, que cualquiera puede ver sin iniciar sesión
- dar distintos permisos a cada usuario: Vendedor, Supervisor o Sistema

## Modelos

| Modelo | Archivo | Qué guarda |
|---|---|---|
| `carniceria.articulo` | `models/articulo.py` | Descripción, categoría, IVA, precio y si está publicado en la web |
| `res.partner` (heredado) | `models/cliente.py` | Los contactos de Odoo, con dos campos nuevos: `dni` y `condicion_iva` |
| `carniceria.venta` | `models/venta.py` | Cabecera: número de serie, número de venta, fecha, cliente y total |
| `carniceria.venta.linea` | `models/venta.py` | Detalle: artículo, cantidad, precio unitario y subtotal |

Una venta tiene muchas líneas (`One2many`), y cada línea pertenece a una venta (`Many2one`).

### Cómo se calcula una venta

- **Número de venta:** lo da una secuencia de Odoo al guardar (00000001, 00000002...).
- **Precio unitario:** se copia del artículo y queda guardado en la línea. Si después cambia el precio del artículo, las ventas anteriores no cambian.
- **Subtotal:** cantidad x precio unitario. La cantidad acepta decimales, para vender por kilo.
- **Total:** suma de los subtotales. El IVA es informativo y no se suma al total.

## Herencia

| Dónde | Cómo | Para qué |
|---|---|---|
| Clientes | `_inherit = 'res.partner'` | Aprovechar los contactos de Odoo en lugar de crear otra tabla |
| Formulario de clientes | `inherit_id` y `xpath` | Agregar los dos campos al formulario que ya existe |
| Ventas | `_inherit = ['mail.thread']` | Tener el historial de cambios |
| Grupos | `implied_ids` | Que cada grupo reciba los permisos del anterior |

## Permisos

Hay tres grupos encadenados: Sistema hereda de Supervisor, y Supervisor hereda de Vendedor.

| | Vendedor | Supervisor | Sistema |
|---|---|---|---|
| Artículos y clientes | Solo ver | Crear, modificar y borrar | Crear, modificar y borrar |
| Crear ventas | Sí | Sí | Sí |
| Ver ventas | Solo las propias | Todas | Todas |
| Modificar ventas | Solo las propias | Solo las propias | Todas |
| Borrar ventas | No | No | Sí |

- `security/security.xml`: los grupos y las reglas que indican sobre qué ventas actúa cada uno.
- `security/ir.model.access.csv`: qué puede hacer cada grupo con cada modelo.

**Importante:** Odoo les da a los usuarios nuevos el permiso "Creación de contactos". Hay que quitárselo a los vendedores para que no puedan modificar clientes.

Un artículo que ya fue vendido no se puede borrar, para conservar las ventas anteriores.

## Lista de precios web

Dirección: <http://localhost:8069/carniceria/precios>

Muestra descripción, categoría, precio e IVA de los artículos publicados, ordenados por categoría.

- `controllers/main.py`: busca los artículos y le pasa los datos a la plantilla.
- `views/templates.xml`: la página, con su CSS.

## Instalación

1. El `docker-compose.yml` tiene que incluir la carpeta `TPFINAL` en el servicio `web`:

   ```yaml
   command: odoo --addons-path=/mnt/extra-addons,/mnt/extra-addons/TPFINAL
   ```

2. Levantar Odoo con `docker compose up -d` y entrar a <http://localhost:8069>.
3. Activar el modo desarrollador desde **Ajustes**.
4. En **Aplicaciones**, usar **Actualizar lista de aplicaciones**, buscar `carniceria` y activarla.
5. Asignar el grupo de cada usuario en **Ajustes → Usuarios**. El administrador queda como Sistema.

## Prueba rápida

1. Crear un artículo con precio 1000 y "Publicado en la web" tildado.
2. Crear un cliente con DNI y condición frente al IVA.
3. Crear una venta de 1,5 unidades de ese artículo: el total tiene que ser 1500.
4. Cambiar el precio del artículo: la venta tiene que seguir en 1500.
5. Abrir la lista de precios: el artículo tiene que aparecer con el precio nuevo.
