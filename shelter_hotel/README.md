# Shelter Hotel (`shelter_hotel`)

Gestiona las **plazas en casas de acogida** («habitaciones») y las **reservas** que asignan un animal a una plaza entre dos fechas.

- **Depende de:** `shelter_pet`.
- **Versión:** 19.0.1.0.0.

## Funcionalidad

### Plazas (`shelter.room`)
- **Casa y ubicación:** `home_id` (casa de acogida, obligatoria). `location_id`, `city`, `state_id`, `country_id`, `phone` y `shelter_note` se toman del contacto.
- **Datos de la plaza:** `type` (perro o gato), `date_begin`, `date_end` y `active`.
- **`available`:** cálculo almacenado. Vale verdadero si la plaza está activa y **todas** sus reservas están marcadas como `done`.
- **`name`:** cálculo almacenado con la forma «Casa - tipo (fecha inicio)».
- Tiene chatter y actividades.

### Reservas (`shelter.reservation`)
- **Animal:** `pet_id` admite solo animales que no estén en preadopción ni adoptados (`stage_pp_id.code`).
- **Plaza:** `room_id`. El formulario solo ofrece plazas disponibles.
- **Campos relacionados con la plaza:** `home_id`, `location_id`, `city` y `type`.
- **Fechas y estado:** `date_begin`, `date_end`, `done` y `comment`.
  Marcar `done` libera la plaza (ver `available`).
- **`name`:** «Animal(Casa)».
- **Vistas:** calendario, lista y formulario.

### Botones inteligentes
- **Contacto:** número de reservas y de plazas.
- **Producto (plantilla y variante):** número de reservas.
- **Plaza:** número de reservas.

### Menús
Dentro de **Shelter** (`stock.group_stock_user`): Pets, Reservations y Rooms.

### Permisos (`security/ir.model.access.csv`)
| Modelo | Usuario interno | Usuario de inventario | Responsable de inventario |
|---|---|---|---|
| `shelter.room` | lectura | lectura | todo |
| `shelter.reservation` | — | todo | todo |

## Historial de la migración a 19.0
- **Campo eliminado:** `res.partner.mobile` ya no existe en v19 y se quitó de la plaza.
- **Contadores y cálculos:** recorren todos los registros, no solo uno.

## Puntos delicados y deuda conocida
- **Solapes:** no se impiden reservas que se solapen en la misma plaza. `available` solo mira `done`, no las fechas.
- **Etiqueta repetida:** `shelter_room_count` en `res.partner` tiene la etiqueta «Reservations», igual que `shelter_reservation_count`.
  En la vista se muestra como «Rooms».
- **Tipo de plaza:** `type` está fijo a perro o gato en el código. Para añadir especies, cambiar la selección y traducirla.
- **Sin tests:** no hay pruebas automáticas.

## Traducciones
`i18n/es.po` (ver el README de `shelter_pet` para exportar o importar).
