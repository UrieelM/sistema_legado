package trivia;

import org.junit.Test;
import static org.junit.Assert.*;

public class QuestionDeckTest {

    @Test
    public void nextQuestionReturnsQuestionOfCorrectCategory() {
        QuestionDeck deck = new QuestionDeck();
        String question = deck.nextQuestion("Pop");
        assertTrue(question.startsWith("Pop Question"));
    }

    @Test
    public void nextQuestionConsumesQuestionsInOrder() {
        QuestionDeck deck = new QuestionDeck();
        assertEquals("Science Question 0", deck.nextQuestion("Science"));
        assertEquals("Science Question 1", deck.nextQuestion("Science"));
        assertEquals("Science Question 2", deck.nextQuestion("Science"));
    }

    @Test
    public void geographyCategoryExistsAndHasQuestions() {
        QuestionDeck deck = new QuestionDeck();
        String question = deck.nextQuestion("Geography");
        assertNotNull(question);
        assertEquals("Geography Question 0", question);
    }
}
