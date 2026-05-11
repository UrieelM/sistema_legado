package trivia;

import org.junit.Test;
import static org.junit.Assert.*;

public class PlayerTest {

    @Test
    public void newPlayerHasInitialState() {
        Player player = new Player("Chet");
        assertEquals("Chet", player.getName());
        assertEquals(0, player.getPosition());
        assertEquals(0, player.getCoins());
        assertFalse(player.isInPenaltyBox());
    }

    @Test
    public void advanceToUpdatesPosition() {
        Player player = new Player("Chet");
        player.setPosition(5);
        assertEquals(5, player.getPosition());
    }

    @Test
    public void addCoinIncrementsCoins() {
        Player player = new Player("Chet");
        player.addCoin();
        assertEquals(1, player.getCoins());
    }

    @Test
    public void sendToPenaltyBoxSetsInPenaltyBoxToTrue() {
        Player player = new Player("Chet");
        player.setInPenaltyBox(true);
        assertTrue(player.isInPenaltyBox());
    }

    @Test
    public void hasWonReturnsTrueWhenCoinsReachWinningAmount() {
        Player player = new Player("Chet");
        assertFalse(player.hasWon(6));
        for(int i = 0; i < 6; i++) {
            player.addCoin();
        }
        assertTrue(player.hasWon(6));
    }
}
