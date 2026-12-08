# Custom Zafiro (`custom_zafiro`)

Personalizaciones propias de **Zafiro**. También contiene el **script de migración de 16.0 a 19.0** de su base de datos.

- **Depende de:** `shelter_website`, `calendar` y `muk_web_theme`.
- **Versión:** 19.0.1.0.0.

## Funcionalidad
- **Pedidos de venta:** el número del pedido (`name`) se puede editar (`views/sale_order_views.xml`).
- **Calendario:** se abre por defecto en vista mensual (`views/calendar_event_views.xml`).
- **Tienda online** (`views/website_templates.xml`):
  - el enlace «Todos los productos» pasa a «Todos los peludos»;
  - el título de `/shop` sin categoría ni búsqueda pasa a «Todos los peludos».
- **Textos fijados en la migración:** sobre las copias de las plantillas del sitio web, no sobre el código del módulo:
  - el carrito de la cabecera se llama «Mis peludos»;
  - la cabecera lleva el teléfono y el correo de Zafiro.

## Migración `migrations/19.0.1.0.0/post-migration.py`
Se ejecuta una sola vez, al actualizar el módulo a 19.0.1.0.0 durante OpenUpgrade.
El procedimiento completo y los scripts están en la carpeta `zafiro-mig19`, en su `README.md`.

1. **`_migrate_muk_colors`:** borra la personalización de colores de MuK de v16, que rompía los recursos y los PDF.
   Después aplica `color_brand #7691c7` y `color_primary #f9bd73` con `muk_web_colors`.
2. **`_reset_website_template_copies`:** las copias por sitio web de vistas estándar, hechas con el editor, se reinician al arch de v19.
   - Quedan fuera las páginas y lo que está en `KEEP_WEBSITE_VIEWS` (`footer_custom` y `footer_copyright_company_name`).
   - Después se reaplican los textos de `WEBSITE_TEXT_FIXES`.
   - **No** se conserva la copia de `header_call_to_action`: sus variantes de v19 hacen xpath a `oe_unremovable` y darían error 500.
3. **`_disable_product_terms`:** desactiva `website_sale.product_terms_and_conditions` en cada sitio web.
4. **`_set_header_contact`:** sustituye en la cabecera el teléfono y el correo de ejemplo (`HEADER_CONTACT`) por los de Zafiro.
5. **`_archive_unused_pricelists`:** si las tarifas están desactivadas, archiva las tarifas sin reglas.
   En v19, guardar los ajustes las archivaría igualmente y mostraría un aviso.
6. **`_set_appbar_image`:** pone el logo de la compañía como imagen de la barra lateral de MuK
   si esta es la imagen genérica. La detecta por su sha1.

El script es específico de la base de datos de Zafiro. Para otra protectora, copiar las funciones que hagan falta, no el módulo.

## Puntos delicados
- **Validar con producción:** `openupgrade_framework` convierte los errores de vista en avisos.
  Cualquier cambio en el script de migración se valida con la configuración de producción y `scan_views.py`, en `zafiro-mig19`.
- **Copias de plantillas:** los cambios de texto en la web se hacen con plantillas heredadas en `views/website_templates.xml`,
  no editando copias del sitio web. Las copias se quedan con el arch de una versión y se rompen en la siguiente migración.
- **Si cambia el contacto:** si cambian el teléfono o el correo, editarlos en el editor web. El script no se vuelve a ejecutar.

## Pendiente o revisión manual
- La barra superior «contact» de v16 (teléfono, correo y redes) no existe en v19. Si se quiere recuperar, hacerlo en el editor web.
- El color de fondo de la barra de apps de MuK (#c4e2df) no es configurable en v19.
