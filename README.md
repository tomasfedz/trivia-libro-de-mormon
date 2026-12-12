# 📜 Trivia del Libro de Mormón

Trivia en español con **150 preguntas** sobre el Libro de Mormón: personajes,
lugares, números y fechas, objetos y registros, guerras, profecías y
enseñanzas, historia del relato y datos curiosos — de 1 Nefi a Moroni.
Cada pregunta trae 4 opciones, un dato explicativo breve y la referencia
exacta (libro capítulo:versículo) para poder verificarla.

**Jugala acá:** https://tomasfedz.github.io/trivia-libro-de-mormon/

## Cómo jugar

1. Elegí cuántas preguntas querés: 10, 20, 40, 80 o las 150.
2. Elegí una categoría o jugá mezcladas.
3. Respondé: el feedback es inmediato, con el dato y la referencia.
4. Puntos según dificultad: fácil 100 · media 200 · difícil 300,
   más bonus de racha (+10 por cada acierto consecutivo previo, hasta +100).
5. Al final ves tu resultado, repasás las que fallaste y podés jugar de nuevo.
   Tu récord queda guardado en tu navegador (localStorage).

## Archivos

- `index.html` — el sitio completo y autocontenido (CSS, JS e ilustraciones
  realistas embebidas, sin dependencias externas). Funciona abriendo el
  archivo directamente y en GitHub Pages.
- `images.json` — las 4 ilustraciones (planchas, barco de Nefi, árbol de la
  vida y templo) como data URI; son ilustraciones originales generadas para
  este proyecto, no imágenes del sitio de la Iglesia.
- `questions.json` — el banco completo de las 150 preguntas (la misma data
  que usa el `index.html`).
- `build.py` — genera `index.html` y `questions.json` desde una única fuente
  de datos, para que siempre coincidan.
- `verify.py` — verificación automática del banco y del JavaScript.

## Nota

Proyecto personal y **no oficial**, hecho para estudiar y divertirse.
El Libro de Mormón es escritura de La Iglesia de Jesucristo de los Santos
de los Últimos Días; este sitio no es un sitio oficial de la Iglesia ni está
respaldado por ella.
