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
**Resolución y perspectiva del negocio:** Se añadió `setInPenaltyBox(false)` dentro del bloque donde un jugador sale de la caja de penalización y responde correctamente. Desde el punto de vista del negocio y las reglas del juego, cuando un jugador cae en la penalización, tiene la oportunidad de salir y redimirse si saca una tirada impar. Al responder correctamente esa pregunta, debería reincorporarse completamente al juego regular y tener las mismas posibilidades de ganar que los demás. Sin embargo, con este bug, el jugador quedaba atrapado permanentemente como "penalizado", arruinando su experiencia de juego y rompiendo las reglas establecidas.
Para mantener verde el Golden Master, fue necesario replicar la corrección del bug y el typo exactamente igual en `GameOld.java`, ya que el oráculo original tenía los mismos defectos y no pasaba los tests al corregirlos solo en `Game.java`.

## 5. CAMBIO DE REQUISITO: CATEGORÍA GEOGRAPHY

Al intentar añadir la categoría "Geography" en las posiciones 3, 7 y 11, la lógica del juego cambia inevitablemente. El test Golden Master falló al ejecutar `mvn test` después de hacer el cambio exclusivamente en `Game.java`.

**Por qué falló y por qué es correcto que lo haga:**
El test de Caracterización (Golden Master) asegura que el comportamiento del nuevo código sea *100% idéntico* al del código antiguo (`GameOld.java`). Al introducir una nueva característica, las salidas y el flujo del juego divergen deliberadamente. Un buen test de regresión **debe** romperse si la lógica de negocio cambia, ya que su propósito es detectar cualquier modificación en el comportamiento.

**Clases Modificadas:**
Para integrar completamente la categoría "Geography", se modificaron las siguientes clases:
- `QuestionDeck.java`: Se añadió la cola de "Geography" y se pobló con 50 preguntas en su constructor.
- `Game.java`: Se modificó el método `currentCategory()` para mapear las posiciones correspondientes (3, 7, 11) a la categoría "Geography".
- `GameOld.java`: Se introdujo de manera sucia el código equivalente (lista en paralelo, sentencias de impresión) para poder restaurar la integridad del oráculo.

**Comparación de esfuerzo: legacy vs refactorizado:**
Implementar este nuevo requisito dejó en evidencia las enormes ventajas del código limpio:
- **En el código refactorizado (Game + QuestionDeck):** El esfuerzo fue mínimo y sin fricciones. Gracias a su **alta cohesión**, el manejo de preguntas está centralizado. Bastó con agregar una nueva clave en el mapa de `QuestionDeck` y una pequeña condición en `currentCategory()`. La modularidad evitó tocar la lógica principal de turnos o colas individuales.
- **En el código legacy (GameOld):** El esfuerzo fue alto y arriesgado. Su **alto acoplamiento** nos forzó a declarar una nueva variable de instancia `LinkedList`, inicializarla en el constructor junto a las demás, modificar una larga cadena de condicionales con números mágicos en `currentCategory()`, y finalmente duplicar lógica de desencolado e impresión en `askQuestion()`. Todo esto dispersa el conocimiento del dominio por la clase entera.
