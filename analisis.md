# Ficha de Análisis de Game.java

## 1. OLORES DE CÓDIGO DETECTADOS

- [x] **Método demasiado largo:** El método `roll(int roll)` (líneas 53-87) tiene 35 líneas y hace múltiples cosas: comprueba si el jugador está en la caja de penalización, mueve al jugador, calcula la nueva categoría, e imprime la pregunta.
- [x] **Nombres engañosos o que no revelan la intención:** 
  - `places` (línea 9) debería ser `positions` o `currentPlayerPosition`.
  - `purses` (línea 10) debería ser `coins`.
  - `isPlayable()` (línea 34) debería llamarse `hasEnoughPlayers()`.
  - `add()` (línea 38) debería ser `addPlayer()`.
- [x] **Duplicación de código:** El bloque que calcula la nueva posición del jugador e imprime la categoría (líneas 63-69 y líneas 78-84) está duplicado casi idénticamente en las dos ramas del `if (inPenaltyBox)`. Además, la lógica de incrementar monedas y comprobar si se ha ganado en `handleCorrectAnswer` está duplicada (líneas 119-128 y 139-149).
- [x] **Uso de índices paralelos:** Los arrays `players`, `places`, `purses` y `inPenaltyBox` (líneas 8-11) son todos arreglos de tamaño 6 que utilizan el mismo índice (`currentPlayer`) para representar el estado de una misma entidad (el jugador).
- [x] **Números mágicos sin nombre:** 
  - `50` (línea 22): el número de preguntas por categoría.
  - `12` (línea 63): el tamaño del tablero.
  - `6` (línea 165 en `didPlayerWin`): el número de monedas para ganar.
- [x] **Mezcla de responsabilidades:** La clase `Game` maneja el estado de cada jugador, la lógica del tablero, la colección de preguntas (categorías), y el control de turnos. Todo está mezclado en una sola clase gigante.

## 2. RESPONSABILIDADES QUE DEBERÍAN ESTAR SEPARADAS

- Lógica de un jugador individual (mantener su nombre, posición en el tablero, cantidad de monedas y estado de penalización).
- Gestión del mazo de preguntas por categoría (inicialización de preguntas y extracción de la siguiente pregunta de cada tema).
- Lógica del turno (tirar dado, calcular la nueva posición, y responder).
- Control general del juego (agregar jugadores, comprobar victoria y manejar el índice del jugador actual).

## 3. ABSTRACCIONES AUSENTES

- **Player:** Una clase que encapsule `name`, `position` (antes `places`), `coins` (antes `purses`) y `inPenaltyBox`.
- **QuestionDeck / QuestionCategory:** Una clase que encapsule las cuatro colas de preguntas (`popQuestions`, `scienceQuestions`, `sportsQuestions`, `rockQuestions`) y tenga el método `askQuestion(category)`.

## 4. EL TYPO Y EL BUG

- **Typo:** En la línea 138 de `Game.java`, dice `System.out.println("Answer was corrent!!!!");`. Debería decir `correct!!!!`.
- **Bug Lógico:** Un jugador que entra en la caja de penalización (`inPenaltyBox[currentPlayer] = true;` en la línea 156) **nunca sale de ella**. El código evalúa `isGettingOutOfPenaltyBox = true` para dejarle jugar un turno si tira un número impar, pero jamás vuelve a establecer `inPenaltyBox[currentPlayer] = false;` ni en `roll()` ni en `handleCorrectAnswer()`. Por lo tanto, en su siguiente turno volverá a estar penalizado. El Golden Master no lo detecta porque `GameOld.java` tiene exactamente el mismo bug, haciendo que el "oráculo" esté corrupto para esta regla en particular y las salidas de ambos coincidan.

---

## ITINERARIO TENTATIVO (Ordenado de menos a más arriesgado)

1. **Renombrar** variables y métodos engañosos (`places` -> `positions`, `purses` -> `coins`, `isPlayable` -> `hasEnoughPlayers`, etc.). *(Nivel Básico)*
2. Extraer **números mágicos** a constantes (`BOARD_SIZE = 12`, `WINNING_COINS = 6`). *(Nivel Básico)*
3. **Extraer métodos** pequeños (e.g. `nextPlayer()`, `movePlayer()`). *(Nivel Básico)*
4. Crear la clase **`Player`** campo por campo y eliminar los arrays paralelos. *(Nivel Intermedio)*
5. Mover los comportamientos correspondientes dentro de `Player` (`advanceTo`, `addCoin`, etc.). *(Nivel Intermedio)*
6. Extraer **`QuestionDeck`** para encapsular las listas y limpiar `askQuestion()`. *(Nivel Avanzado)*
7. Simplificar la lógica de turno en `roll()` y `handleCorrectAnswer()`. *(Nivel Avanzado)*
8. **Corregir el typo y el bug** en ambas clases comprobando el Golden Master. *(Bloque 3)*
9. Implementar el **cambio de requisito** (Categoría "Geography"). *(Bloque 4)*
