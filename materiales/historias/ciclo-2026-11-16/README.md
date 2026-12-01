# Historias del 16/11/2026 · Ciclo menstrual: movimiento y hábitos

Serie educativa de dos placas sobre cómo acompañar el cuerpo durante los días del ciclo. No vende nada directamente: posiciona a Jimena como referente en entrenamiento de fuerza para mujeres y abre conversación.

## La secuencia sugerida

Las dos placas solas se sentían vacías, así que la serie va acompañada:

| # | Tipo | Contenido |
|---|---|---|
| 1 | Video selfie, 10 a 15 s | Jimena a cámara: "¿Te pasa que esos días te sentís hinchada y lo último que querés es moverte?". Texto arriba: "¿Te pasa?" |
| 2 | Encuesta | "¿Entrenás durante el ciclo?" → "Sí 💪" / "Lo evito 🙈" |
| 3 | Placa | `historia-01-movimiento-y-bienestar.jpg` |
| 4 | Video, 5 a 10 s | Jimena entrenando. Texto: "Esos días también podés entrenar fuerza. Ajustás la carga, no lo suspendés." |
| 5 | Placa | `historia-02-5-habitos.jpg`, con el fragmento de música más largo |
| 6 | Sticker de preguntas | "¿Qué es lo que más te cuesta esos días?" o el CTA "Respondé RAÍZ y te escribo" |

Música suave en las placas, la misma en toda la serie. Al terminar, a una destacada tipo "🌸 Ciclo y bienestar".

## Las placas

1080×1920. Paleta pedida por Jimena para esta serie: lila, rosa empolvado, beige y blanco. Títulos en Lora, texto en Poppins. Firma "MÉTODO RAÍZ" con la raíz del isotipo recoloreada en lila (`raiz-lila.png`).

| Archivo | Foto |
|---|---|
| `historia-01-movimiento-y-bienestar.jpg` | `jime-sentadilla.jpg`, sentadilla con barra |
| `historia-02-5-habitos.jpg` | `jime-feliz.jpg`, cuerpo entero contra la pared |

Las fotos se toman de `materiales/presentacion-metodo-raiz/img/`, sin retocar: el marco en arco es solo diseño.

Se generan con `python3 materiales/historias/ciclo-2026-11-16/build-placas.py` a partir de `placa-1.html`, `placa-2.html` y `base.css`.

**Placa 1.** Título: "¿Sabías que moverte puede ayudarte durante los días del ciclo?". Texto: "Moverte, ya sea caminando, con movilidad o entrenando fuerza a tu medida, favorece el tránsito intestinal y puede aliviar la sensación de hinchazón." Frase destacada: "No entrenamos solamente para vernos mejor, también para sentirnos mejor."

**Placa 2.** Título: "5 hábitos para acompañar tu cuerpo durante el ciclo". Seguí entrenando a tu medida y caminá · Hidratate durante el día · Elegí comidas simples y porciones cómodas · Moderá el exceso de sal · Priorizá el descanso. Cierre: "Tu cuerpo necesita acompañamiento, no castigo."

## Decisiones

• **Se sumó la fuerza al mensaje, a pedido de Jimena.** El texto original hablaba solo de actividad "suave o moderada". La evidencia respalda que entrenar fuerza esos días es seguro (los metaanálisis encuentran, como mucho, una baja mínima de rendimiento en los primeros días, muy variable entre mujeres) y la revisión Cochrane de 2019 encontró menos dolor menstrual con ejercicio, aunque con evidencia de baja calidad y casi sin estudios de fuerza. Por eso la placa dice que la fuerza "también ayuda" sin prometerle un efecto específico sobre la hinchazón.
• **Para el público 40+, "ajustá según cómo te sientas" antes que reglas por fase.** Con la perimenopausia muchos ciclos son irregulares y una regla fija por fase no les sirve.
• **La placa 2 tiene 5 ítems,** una excepción al criterio de 4 como máximo. Fue el texto que pidió Jimena. Por eso lleva el fragmento de música más largo.
• **Paleta distinta a la del sitio** (bordó y bronce). Funciona para una serie temática; si se repite, conviene definirla como "línea bienestar" para que el feed no se lea como un cambio de marca.

## Pendiente

• Las dos fotos ya se usaron en las placas del lanzamiento (semana 1). Cuando haya fotos nuevas de Jimena entrenando, conviene reemplazarlas.
