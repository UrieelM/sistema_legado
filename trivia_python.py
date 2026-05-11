class Player:
    def __init__(self, name):
        self.name = name
        self.position = 0
        self.coins = 0
        self.in_penalty_box = False

    def __str__(self):
        return self.name

class QuestionDeck:
    def __init__(self):
        self.questions_by_category = {
            "Pop": [],
            "Science": [],
            "Sports": [],
            "Rock": [],
            "Geography": []
        }
        for i in range(50):
            self.questions_by_category["Pop"].append(f"Pop Question {i}")
            self.questions_by_category["Science"].append(f"Science Question {i}")
            self.questions_by_category["Sports"].append(f"Sports Question {i}")
            self.questions_by_category["Rock"].append(f"Rock Question {i}")
            self.questions_by_category["Geography"].append(f"Geography Question {i}")

    def next_question(self, category):
        return self.questions_by_category[category].pop(0)

class Game:
    BOARD_SIZE = 12
    WINNING_COINS = 6

    def __init__(self):
        self.players = []
        self.question_deck = QuestionDeck()
        self.current_player_index = 0
        self.is_getting_out_of_penalty_box = False

    def add_player(self, player_name):
        player = Player(player_name)
        player.position = 1
        self.players.append(player)
        
        print(f"{player_name} was added")
        print(f"They are player number {len(self.players)}")
        return True

    def how_many_players(self):
        return len(self.players)

    def has_enough_players(self):
        return self.how_many_players() >= 2

    def roll(self, roll_value):
        player = self.players[self.current_player_index]
        print(f"{player} is the current player")
        print(f"They have rolled a {roll_value}")

        if player.in_penalty_box:
            if roll_value % 2 != 0:
                self.is_getting_out_of_penalty_box = True
                print(f"{player} is getting out of the penalty box")
                self._move_player_and_ask_question(roll_value)
            else:
                print(f"{player} is not getting out of the penalty box")
                self.is_getting_out_of_penalty_box = False
        else:
            self._move_player_and_ask_question(roll_value)

    def _move_player_and_ask_question(self, roll_value):
        player = self.players[self.current_player_index]
        player.position += roll_value
        if player.position > self.BOARD_SIZE:
            player.position -= self.BOARD_SIZE
            
        print(f"{player}'s new location is {player.position}")
        print(f"The category is {self._current_category()}")
        self._ask_question()

    def _ask_question(self):
        print(self.question_deck.next_question(self._current_category()))

    def _current_category(self):
        player = self.players[self.current_player_index]
        # Position is 1-indexed, we subtract 1 as in original code logic
        if player.position - 1 == 0: return "Pop"
        if player.position - 1 == 4: return "Pop"
        if player.position - 1 == 8: return "Pop"
        if player.position - 1 == 1: return "Science"
        if player.position - 1 == 5: return "Science"
        if player.position - 1 == 9: return "Science"
        if player.position - 1 == 2: return "Geography"
        if player.position - 1 == 6: return "Geography"
        if player.position - 1 == 10: return "Geography"
        return "Rock"

    def handle_correct_answer(self):
        player = self.players[self.current_player_index]
        
        if player.in_penalty_box:
            if self.is_getting_out_of_penalty_box:
                print("Answer was correct!!!!")
                player.in_penalty_box = False
                player.coins += 1
                print(f"{player} now has {player.coins} Gold Coins.")
                
                winner = self._did_player_win()
                self._next_player()
                return winner
            else:
                self._next_player()
                return True
        else:
            print("Answer was correct!!!!")
            player.coins += 1
            print(f"{player} now has {player.coins} Gold Coins.")
            
            winner = self._did_player_win()
            self._next_player()
            return winner

    def wrong_answer(self):
        player = self.players[self.current_player_index]
        print("Question was incorrectly answered")
        print(f"{player} was sent to the penalty box")
        player.in_penalty_box = True
        
        self._next_player()
        return True

    def _next_player(self):
        self.current_player_index += 1
        if self.current_player_index == len(self.players):
            self.current_player_index = 0

    def _did_player_win(self):
        player = self.players[self.current_player_index]
        return not (player.coins == self.WINNING_COINS)
