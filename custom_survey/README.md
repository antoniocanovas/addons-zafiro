# Custom Survey (`custom_survey`)

Mejoras de **Encuestas** que usa Zafiro en los cuestionarios a adoptantes y casas de acogida.

- **Depende de:** `survey`.
- **Versión:** 19.0.1.0.0.

## Funcionalidad
- **Puntuación en la lista de respuestas:** muestra `scoring_total` junto al porcentaje (`views/survey_user_views.xml`).
- **Informe PDF «Survey Answers»** (`report/survey_user_input_report.xml`), en el menú Imprimir de `survey.user_input`.
  Muestra las respuestas de un participante:
  - agrupadas por sección y numeradas de forma continua;
  - con la respuesta correcta y la puntuación obtenida sobre la máxima en cada pregunta;
  - con el total.

  La lógica es esta:
  - `survey.user_input._get_report_sections()`: las preguntas respondidas que se imprimen (`_get_print_questions`), agrupadas por página.
  - `survey.user_input._get_report_max_score()`: la suma de las puntuaciones máximas.
  - `survey.question._get_max_score()`: la máxima de cada pregunta, con las mismas reglas que
    `survey.user_input._compute_scoring_values`. Opción única: la mejor respuesta positiva. Opción múltiple: la suma de las positivas.
    Pregunta puntuada: `answer_score`.
  - Estilos en `static/src/scss/survey_report.scss`, en el paquete `web.report_assets_common`.

## Historial de la migración a 19.0
Se eliminó la plantilla que ocultaba los gráficos de resultados en la página final de la encuesta.
v19 ya no muestra esos gráficos ahí.

## Pendiente
- **PDF sin probar en producción v19.** wkhtmltopdf carga los estilos desde `web.base.url` (`https://www.zafiroprotectora.com`),
  que hasta el cambio de DNS apunta a la v16.
  Probarlo cuando el dominio apunte a la v19. Si falla, revisar primero `web.base.url` y `report.url`, y después el SCSS.

## Puntos delicados
- **Regla de puntuación duplicada:** `_get_max_score()` copia la regla de Odoo. Si Odoo cambia cómo puntúa, hay que cambiarla también aquí.
- No hay tests.

## Traducciones
`i18n/es.po` (ver el README de `shelter_pet`).
