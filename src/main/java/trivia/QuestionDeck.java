package trivia;

import java.util.HashMap;
import java.util.LinkedList;
import java.util.Map;

public class QuestionDeck {
    private static final int QUESTIONS_PER_CATEGORY = 50;
    private final Map<String, LinkedList<String>> questionsByCategory = new HashMap<>();

    public QuestionDeck() {
        questionsByCategory.put("Pop", new LinkedList<>());
        questionsByCategory.put("Science", new LinkedList<>());
        questionsByCategory.put("Sports", new LinkedList<>());
        questionsByCategory.put("Rock", new LinkedList<>());
        questionsByCategory.put("Geography", new LinkedList<>());

        for (int i = 0; i < QUESTIONS_PER_CATEGORY; i++) {
            questionsByCategory.get("Pop").addLast("Pop Question " + i);
            questionsByCategory.get("Science").addLast("Science Question " + i);
            questionsByCategory.get("Sports").addLast("Sports Question " + i);
            questionsByCategory.get("Rock").addLast("Rock Question " + i);
            questionsByCategory.get("Geography").addLast("Geography Question " + i);
        }
    }

    public String nextQuestion(String category) {
        return questionsByCategory.get(category).removeFirst();
    }
}
