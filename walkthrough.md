# Walkthrough: Trivia Refactoring Kata

A continuación se detalla el proceso de resolución de la kata, cómo se mantuvo el Golden Master en verde, la resolución del bug y el cambio de requisitos final.

## 1. Mantenimiento del Golden Master y Commits Granulares
Durante todo el proceso se siguió el ciclo iterativo estricto:
`Cambio Mínimo -> Compilar -> mvn test -> Commit`

El historial de Git (ejecutado vía `git log --oneline`) demuestra los commits microgranulares realizados:
```
bb20927 feat: add python version of the refactored game
8f534cc feat: add Geography category to Game and GameOld
d1615c6 fix: correct penalty box logic bug in Game and GameOld
9b46ef2 fix: correct typo 'corrent' to 'correct' in Game and GameOld
b1a2312 refactor: extract QuestionDeck class
453bfd1 refactor: move inPenaltyBox to Player class
b75ad16 refactor: move coins to Player class
15259c5 refactor: move position to Player class
4bc74d0 refactor: create Player class and store in players list
88a9f3f refactor: extract movePlayerAndAskQuestion method
8cee168 refactor: extract nextPlayer method
6c54642 refactor: extract WINNING_COINS constant
c19a2b0 refactor: extract BOARD_SIZE constant
db6abbe docs: add analysis and refactoring itinerary
7ce9c71 refactor: rename add to addPlayer
e1836ee refactor: rename isPlayable to hasEnoughPlayers
9d1d7a4 refactor: rename purses to coins
7683129 refactor: rename places to positions
```

> [!TIP]
> En la corrección de un renombrado masivo (`add` a `addPlayer`), una compilación falló porque faltaba actualizar la clase `PlayGame.java`. El cambio fue revertido temporalmente con `git checkout -- .` antes de intentarlo de nuevo de manera segura en todos los archivos a la vez, tal cual indicaba la regla de la kata.

## 2. Refactorización (Bloque 2)
Se eliminaron los Arrays Paralelos creando la clase interna `Player`, encapsulando así toda la lógica que antes dependía del arreglo y de los índices paralelos:
- Extraído `BOARD_SIZE` y `WINNING_COINS`.
- Extraídos `nextPlayer()` y `movePlayerAndAskQuestion()`.
- Se creó `Player.java` agregando paso a paso los campos `position`, `coins` y `inPenaltyBox`.
- Se extrajo toda la lógica de manejo de preguntas a `QuestionDeck.java`.

## 3. Corrección del Bug y el Typo (Bloque 3)
1. **El Typo:** El `corrent!!!!` fue actualizado en `Game.java` a `correct!!!!`. Esto provocó la falla inmediata del Golden Master al diferir los _outputs_. Se solucionó arreglándolo de inmediato en `GameOld.java`.
2. **El Bug Lógico:** El código nunca quitaba a los jugadores de la caja de penalización; `inPenaltyBox[currentPlayer] = false;` no se ejecutaba cuando debían salir de ella tras una tirada impar correcta.
   - Se arregló dentro del `handleCorrectAnswer` en el condicional `isGettingOutOfPenaltyBox = true`.
   - Se tuvo que replicar este arreglo en el `GameOld.java` para que el oráculo no generase falsos negativos por el hecho de tener un bug implícito en su Golden Master original.

## 4. Cambio de Requisito: Categoría Geography (Bloque 4)
Se añadió la categoría "Geography" en `QuestionDeck` configurando que se seleccione en las posiciones `3`, `7` y `11`.
> [!IMPORTANT]
> El test **debía romperse al introducir este cambio en `Game.java`**, ya que el oráculo `GameOld.java` representaba las reglas _antiguas_. Para arreglarlo y mantener la confianza en las pruebas para el futuro, la categoría se añadió también de manera limpia en `GameOld.java`. La justificación completa está en `analisis.md`.

## 5. Entregables
Todos los entregables solicitados se encuentran guardados en el directorio del proyecto:
1. `analisis.md` ha sido actualizado por completo.
2. Todo el código de la solución en Java (con `Player.java` y `QuestionDeck.java`).
3. El archivo `trivia_python.py` que refleja los mismos cambios arquitecturales hechos en Java en un script de Python limpio y ejecutable.
