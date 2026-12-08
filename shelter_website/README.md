# Shelter Website (`shelter_website`)

Publica los animales en la **tienda online** como fichas de adopción: sin precio y sin carrito, con un «Contáctenos» en su lugar.
También añade al formulario de animales los campos de la web.

- **Depende de:** `shelter_pet`, `website_sale` y `website_sale_stock`.
- **Versión:** 19.0.1.0.0.

## Funcionalidad

### `hide_cart` (`product.template`)
Producto con `hide_cart = True` en la web:
- **Sin carrito:** no muestra «Añadir al carrito» ni el botón rápido. En `product.product`, `_is_add_to_cart_allowed()` y
  `_website_show_quick_add()` devuelven `False`.
- **«Contáctenos» en su lugar:** reutiliza el flujo nativo de «no vender a precio 0» (`prevent_zero_price_sale`).
  `_get_additionnal_combination_info()` lo activa y pone a 0 `price`, `list_price` y `compare_list_price`.
  Así el precio no aparece en el HTML, no solo queda oculto por CSS.
- **Listado de la tienda:** la plantilla `products_item_hide_cart_price` quita el bloque de precio.
- **JSON-LD para buscadores:** `_to_markup_data()` quita `offers` (precio) si hay `hide_cart`, y `gtin` (el chip) si es animal.
  Por eso depende de `website_sale_stock`: su override espera `offers` y fallaba con `KeyError` si se cargaba antes.

### Ficha del producto en la web
v19 muestra `description_ecommerce`. La plantilla `product_title_sale_description` muestra `description_sale` cuando no hay
`description_ecommerce`. `description_sale` es la descripción automática de `shelter_pet`: chip, especie, raza…

### Formulario de animales (backend)
En el formulario de animales de `shelter_pet` (`views/product_views.xml`):
- botón «Ir al sitio web»;
- una pestaña con categorías públicas, `hide_cart`, cinta, accesorios y alternativos;
- las imágenes extra del producto.

Además, un filtro por `hide_cart` en la búsqueda de animales.

## Historial de la migración a 19.0
- **`hide_cart`:** en v16 se activaba `prevent_zero_price_sale` en `_get_combination_info`, junto con el módulo OCA
  `website_sale_hide_price`. En v19 ese método cambió y se usa `_get_additionnal_combination_info`.
  `website_sale_hide_price` se **desinstaló** en la migración.
- **Precios ocultos de verdad:** se pusieron a 0 los precios de la combinación y se quitaron del listado y del JSON-LD.
  Antes el precio solo estaba oculto y se veía en el código fuente y en Google.

## Cómo comprobar
- **En la web:** `/shop` sin precios. La ficha de un animal con «Contáctenos» y sin carrito.
- **En el código fuente:** buscar `"price"` en el `<script type="application/ld+json">`; no debe aparecer en productos `hide_cart`.

## Puntos delicados y deuda conocida
- **Overrides frágiles:** `_get_additionnal_combination_info` y `_to_markup_data` son métodos internos de `website_sale`.
  Revisarlos en cada versión mayor. El nombre del primero lleva la errata original de Odoo (`additionnal`).
- **Texto «Contáctenos»:** es la plantilla nativa de precio 0. Si se quiere otro texto, heredar esa plantilla y no reescribir el flujo.
- No hay tests.

## Traducciones
`i18n/es.po` (ver el README de `shelter_pet`).
