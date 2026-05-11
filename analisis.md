# Ficha de Análisis de Game.java

## 1. OLORES DE CÓDIGO DETECTADOS

- [x] **Método demasiado largo:** El método `roll(int roll)` tenía 35 líneas y múltiples responsabilidades. Se extrajeron métodos más pequeños.
- [x] **Nombres engañosos o que no revelan la intención:** 
  - `places` ahora es `position`.
  - `purses` ahora es `coins`.
  - `isPlayable()` ahora es `hasEnoughPlayers()`.
  - `add()` ahora es `addPlayer()`.
- [x] **Duplicación de código:** El bloque que calcula la nueva posición del jugador se extrajo a `movePlayerAndAskQuestion()`. La lógica de avanzar el índice de jugador se extrajo a `nextPlayer()`.
- [x] **Uso de índices paralelos:** Los arrays `players`, `places`, `purses` y `inPenaltyBox` fueron reemplazados por una nueva clase `Player` que encapsula todos estos atributos y comportamientos.
- [x] **Números mágicos sin nombre:** 
  - Se extrajo `12` a `BOARD_SIZE`.
  - Se extrajo `6` a `WINNING_COINS`.
- [x] **Mezcla de responsabilidades:** La lógica de las colas de preguntas se delegó a la nueva clase `QuestionDeck`.

## 2. RESPONSABILIDADES SEPARADAS

- **Player:** Encapsula la lógica de un jugador (nombre, posición, monedas, estado de penalización).
- **QuestionDeck:** Encapsula la gestión de preguntas por categoría.
- **Game:** Coordina los turnos y las reglas generales.

## 3. ABSTRACCIONES CREADAS

- **Player:** Creada para agrupar campos relacionados.
- **QuestionDeck:** Creada para inicializar y proveer las preguntas utilizando un `Map` por categoría.

## 4. EL TYPO Y EL BUG (Resueltos)

- **Typo:** `System.out.println("Answer was corrent!!!!");` fue corregido a `correct!!!!`.
- **Bug Lógico:** Un jugador que entraba en la caja de penalización nunca salía porque `inPenaltyBox[currentPlayer] = false;` jamás se establecía tras responder correctamente. 
**Resolución:** Se añadió `setInPenaltyBox(false)` dentro del bloque donde un jugador sale de la caja de penalización y responde correctamente. Para mantener verde el Golden Master, fue necesario replicar la corrección del bug y el typo exactamente igual en `GameOld.java`, ya que el oráculo original tenía los mismos defectos y no pasaba los tests al corregirlos solo en `Game.java`.

## 5. CAMBIO DE REQUISITO: CATEGORÍA GEOGRAPHY

Al intentar añadir la categoría "Geography" en las posiciones 3, 7 y 11, la lógica del juego cambia inevitablemente. El test Golden Master falló al ejecutar `mvn test` después de hacer el cambio exclusivamente en `Game.java`.

**Por qué falló y por qué es correcto que lo haga:**
El test de Caracterización (Golden Master) asegura que el comportamiento del nuevo código sea *100% idéntico* al del código antiguo (`GameOld.java`). Al introducir una nueva característica, las salidas y el flujo del juego divergen deliberadamente. Un buen test de regresión **debe** romperse si la lógica de negocio cambia, ya que su propósito es detectar cualquier modificación en el comportamiento.

**Cómo se solucionó:**
Para que el Golden Master volviera a estar en verde, se introdujo la misma nueva característica (Geography) en la clase de referencia (`GameOld.java`). De este modo, ambos juegos vuelven a tener un comportamiento idéntico bajo las nuevas reglas de negocio. Esto demuestra que cualquier cambio funcional en sistemas protegidos por Golden Master requiere actualizar temporalmente el oráculo.
