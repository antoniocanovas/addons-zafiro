# Shelter Pets (`shelter_pet`)

Módulo base de la protectora. Cada animal es un **producto** (`pet_ok = True`). Sobre ese producto se registran:
- su ficha (especie, raza, sexo, chip…);
- su etapa en el proceso de acogida y adopción;
- las personas relacionadas: casa de acogida, veterinario, voluntario y rescatador;
- sus tareas de proyecto.

El resto de módulos `shelter_*` dependen de este.

- **Depende de:** `contacts`, `product`, `project`, `stock`, `account`, `project_type` (OCA) y `base_automation`.
- **Versión:** 19.0.1.0.0. Migrado desde 16.0: ver «Historial de la migración a 19.0».

## Funcionalidad

### Animales (`product.template` / `product.product`)
- **Ficha del animal** (`product.template`): `pet_ok`, `pet_origin` (alias), `sex`, `birthdate`, `pet_breed`, `pet_color`, `hair`,
  `pet_vaccine`, `pet_deworming`, `pet_castration`, `pet_behaviour`, `date_start` y `date_finish`.
  - El chip es el `barcode` y la especie es la categoría (`categ_id`).
- **Personas relacionadas:** `home_id` (casa de acogida), `veterinary_id`, `volunteer_id` y `rescuer_id`.
  - En la ficha, los desplegables solo ofrecen contactos con la colaboración correspondiente (dominio sobre `type_char`).
  - `location_id` es la ubicación de almacén de la casa (`home_id.location_id`).
- **Etapa:** `stage_id` (`product.stage`) se muestra como barra de estado y agrupa el kanban.
  - Datos iniciales en `data/product_stage.xml`, con `code`: external, ceproamur, new («Waiting»), available, reserved, preadoption, done y deceased.
  - Otros módulos usan el `code`, nunca el nombre: por ejemplo, `shelter_hotel` excluye `preadoption` y `done`.
  - En `product.product`, `stage_pp_id`, `stage_code`, `stage_sequence` y `stage_tree_sequence` son campos relacionados con la etapa.
- **Descripción de venta automática:** al escribir en `sex`, `birthdate`, `pet_color`, `hair`, `pet_vaccine`, `pet_deworming`,
  `pet_castration`, `pet_breed`, `categ_id` o `barcode` de un animal, se regenera `description_sale` con
  `_get_pet_sale_description()`. Es un texto en español: CHIP, Especie, Raza, Sexo, Fecha de nacimiento, Color, Pelaje,
  Vacunas, Esterilizado y Desparasitado.
  La web la muestra si no hay `description_ecommerce` (ver `shelter_website`).
- **Tareas del animal:** `task_pt_ids` en la plantilla y `task_pp_ids` en la variante.
- **Responsable:** `responsible_id` en `product.product` es el responsable de stock de la plantilla.
  En v19 ese campo depende de la compañía, por eso no se almacena.

### Contactos (`res.partner`)
- **Colaboraciones:** `type_ids` es un Many2many a `partner.type`.
  - Datos iniciales: staff, home, veterinary y volunteer.
  - Los registros no se pueden editar: `name` y `code` son de solo lectura.
  - `type_char` concatena los códigos y es lo que usan los dominios: `('type_char', 'ilike', 'home')`.
- **Pestaña de la protectora:** `shelter_state` (estado del cuestionario: new, sent, approved o fail), `shelter_begin`,
  `shelter_end` y `shelter_note`.
- **Almacén:** `location_id` es su ubicación de almacén, y `shelter_location_id` es la ubicación padre por defecto de la compañía.
- **Tareas:** `shelter_task_ids` es un cálculo no almacenado con las tareas donde es veterinario, voluntario o usuario asignado.

### Tareas (`project.task`)
- **Campos del animal:** `product_id` (el animal), `product_tmpl_id`, `home_id`, `veterinary_id`, `volunteer_id`, `location_id` y `product_image`.
- **Tipo:** `project_type` vale `veterinary`, `network` o `management` según el tipo de proyecto (`project_type` de OCA).
  Se compara con los tipos configurados en la compañía.
- **Vistas:** el kanban muestra el animal, la casa, el veterinario, el voluntario y la foto. El calendario permite día, semana, mes y año.

### Compañía, usuarios y ubicaciones
- `res.company`: `shelter_location_id` y los tres tipos de proyecto (`veterinary_type_id`, `network_type_id`, `management_type_id`),
  en la ficha de la compañía.
- `res.users`: `color`, con selector de color.
- `stock.location`: `partner_id`.

### Menús (`views/menu_views.xml`)
- **Shelter**, para `stock.group_stock_user`: lista, kanban y formulario propios de animales.
  - Vistas `shelter_product_pet_*_view`, sobre `product.product`.
  - Por defecto crea productos `consu` almacenables con `pet_ok`.
- **Veterinary, Network y Management**, para `project.group_project_user`: tareas filtradas por `project_type`.

## Configuración
1. En **Ajustes ▸ Compañía**, rellenar los tres tipos de proyecto y la ubicación padre de la protectora.
2. Crear proyectos con esos tipos.
3. En los contactos, marcar las colaboraciones: casa, veterinario, voluntario o staff.

## Historial de la migración a 19.0
- **Acción automatizada:** «=> Set Pet sale description» (base.automation de v16) se sustituyó por el override de `write()` en `product.template`.
  La acción de color de tareas ya estaba comentada en v16 y no se migró.
- **Campos renombrados:**
  - `task_ids` de partner → `shelter_task_ids`, porque v19 ya tiene un `task_ids` nativo.
  - `priority` → `is_favorite`.
- **Tipo de producto:** `consu` + `is_storable` (en v16 era `product`).
- **`responsible_id`:** ya no se almacena (depende de la compañía en v19).
- **Vistas:** `tree` → `list`, `attrs` → expresiones, chatter nuevo y kanban con `card`.

## Puntos delicados y deuda conocida
- **Etapa por defecto:** `_default_stage` busca la etapa por nombre `'New'`, pero la etapa con código `new` se llama «Waiting».
  La acción del menú fija `default_stage_id: 1` a mano. Si se toca, buscar por `code` y no por nombre ni id.
- **Id XML raro:** el registro `product_stage_ceproamur>` lleva un `>` en el id. No renombrarlo: ya existe así en las bases de datos.
- **Dominios por texto:** los dominios por colaboración usan `ilike` sobre `type_char`. Un código nuevo que contenga otro
  (p. ej. `home2`) coincidiría con los dos.
- **Descripción de venta:** `_get_pet_sale_description()` sobrescribe `description_sale` entero. Si se quiere texto libre,
  ponerlo en `description_ecommerce`.
- **Sin tests:** no hay pruebas automáticas. Probar a mano: crear un animal, cambiar de etapa y crear una tarea veterinaria.

## Traducciones
`i18n/es.po`. Para regenerarlo desde una base de datos con el módulo instalado:
`odoo-bin i18n export -c <conf> -d <bd> -l es shelter_pet`.
Para cargarlo sobre una base existente:
`odoo-bin i18n import -c <conf> -d <bd> -l es -w shelter_pet/i18n/es.po`. El idioma es `es`, no `es_ES`.
