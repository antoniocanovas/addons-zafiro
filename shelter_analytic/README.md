# Shelter Analytic (`shelter_analytic`)

Da a cada animal una **cuenta analítica** propia, para ver lo que cuesta y lo que ingresa: veterinario, comida, donaciones…

- **Depende de:** `shelter_pet` y `product_analytic` (OCA).
- **Versión:** 19.0.1.0.0.

## Funcionalidad
- **Plan analítico «Pets»** (`data/analytic_plan.xml`, `analytic_plan_pets`):
  - Se crea al instalar el módulo.
  - Las compañías sin plan lo reciben como `shelter_analytic_plan`, al instalar y al actualizar (`_set_default_shelter_analytic_plan`).
  - El plan se puede cambiar en la ficha de la compañía.
- **Cuenta automática:** al crear un producto, o al escribir `pet_ok` o `default_code`, si es animal, tiene referencia interna
  y todavía no tiene modelo de distribución, se ejecuta `_create_pet_analytic_account()`:
  1. Busca una cuenta analítica con `code = default_code` o la crea en el plan, con el nombre del animal.
  2. Crea un `account.analytic.distribution.model` de `product_analytic` para ese producto, con el 100 % a esa cuenta.

  Desde ese momento, las líneas de compra y venta de ese producto se imputan solas a la cuenta del animal.
- **Vista:** el formulario de animales de `shelter_pet` muestra los modelos de distribución del producto.

## Historial de la migración a 19.0
- En v16 la cuenta se ponía en `income_analytic_account_id` y `expense_analytic_account_id` del producto, de `product_analytic` 16.
  En v19, `product_analytic` usa modelos de distribución, y el código se reescribió sobre ellos.
- **Zafiro no lo tiene instalado**, ni en v16 ni en v19, así que su migración no tuvo datos que convertir.
  El código v19 no se ha probado con datos reales. Al instalarlo en una base que viene de v16 con cuentas por producto,
  comprobar que la migración OCA de `product_analytic` crea los modelos de distribución.
  Si no los crea, editar cada animal o llamar a `_create_pet_analytic_account()` para que reutilice la cuenta con el mismo código.

## Puntos delicados y deuda conocida
- **Sin referencia, sin cuenta:** si un animal no tiene `default_code`, no recibe cuenta.
  Cuando se le pone la referencia, la cuenta se crea en ese momento.
- **Búsqueda por código en todos los planes:** la cuenta se busca por `code` en cualquier plan. Si otro plan usa el mismo código,
  se reutilizaría esa cuenta.
- **Cambios de nombre o referencia:** la cuenta no cambia de nombre si el animal cambia de nombre.
  Si cambia `default_code` y ya tiene modelo, tampoco se crea una cuenta nueva.
- No hay tests.

## Traducciones
`i18n/es.po` (ver el README de `shelter_pet`).
