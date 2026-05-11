package trivia;

public class Player {
    private final String name;
    private int position = 0;
    private int coins = 0;

    public Player(String name) {
        this.name = name;
    }

    public String getName() {
        return name;
    }

    public int getPosition() {
        return position;
    }

    public void setPosition(int position) {
        this.position = position;
    }

    public int getCoins() {
        return coins;
    }

    public void addCoin() {
        coins++;
    }

    @Override
    public String toString() {
        return name;
    }
}
