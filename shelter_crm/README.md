# Shelter CRM (`shelter_crm`)

Relaciona las **oportunidades de CRM** (solicitudes de adopción) con los **animales** (productos).

- **Depende de:** `crm`, `sale_management` y `shelter_pet`.
- **Versión:** 19.0.1.0.0.

## Funcionalidad
- **Oportunidad (`crm.lead`):** `product_ids` es un Many2many a productos sobre la tabla `product_lead_rel`.
  En el formulario se muestra como kanban bajo la descripción y solo ofrece productos con `sale_ok`.
- **Animal:**
  - `product.product`: `lead_pp_ids`, la inversa de `product_ids`.
  - `product.template`: `lead_pt_ids`, las oportunidades de todas sus variantes.
  - El formulario estándar de producto y el de animales de `shelter_pet` muestran estas oportunidades en una lista.
  - La lista de animales las muestra como etiquetas.
- **`product.lead.rel`:** modelo sobre la misma tabla `product_lead_rel`. Añade `product_tmpl_id` (relacionado y almacenado),
  que es lo que permite `lead_pt_ids`. Todos los usuarios internos tienen acceso completo.

## Puntos delicados y deuda conocida
- La tabla `product_lead_rel` la comparten tres sitios: el Many2many de `crm.lead` y `product.product`, el de `product.template`
  y el modelo `product.lead.rel`.
  - Escribir en `lead_pt_ids` desde la plantilla crearía filas sin `product_id`.
  - Hay que asignar animales siempre desde la oportunidad o desde la variante.
  - Si se refactoriza, sustituir `lead_pt_ids` por un cálculo sobre `product_variant_ids.lead_pp_ids`.
- No hay tests.

## Traducciones
`i18n/es.po` (ver el README de `shelter_pet`).
