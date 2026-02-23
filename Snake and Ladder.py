import random

class SnakesAndLader:
    snakes = { 
        27:5,
        40:3,
        66:45,
        99:60,
        89:48
        }
    ladders= {
        4:25,
        13:46,
        31:69,
        59:81,
        67:92
    }

    def roll_dice(self):
        return random.randint(1,6)
    
    def move_player(self, position):
        dice = self.roll_dice()
        print("Dice rolled:", dice)
        if (position + dice) > 100:
            print("Wait at your postion as dice value is greater than 100")
            return position
        position+=dice
        
        if position in self.ladders:
            print("Hit a ladder awesome climb it now, your postion is", position )
            position = self.ladders[position]
            print("You climbed now your postion is", position )
            
            
        if position in self.snakes:
            print("Oops, bitten by a snake at", position )
            position = self.snakes[position]
            print("No worry, keep moving")
        return position
    
    def play_now(self):
        position = 1
        print("Game started! Let's roll the dice")

        while position!= 100:
            input("Press key to roll the dice")
            position = self.move_player(position)
            print("Current postion:", position)

        print("Hurray, You won the game. Congratulations")


#for two Players:
    def play_now_for_two(self):
        position1 = 1
        position2 = 1
        turn = 1
        print("Game started! Let's roll the dice")

        while position1!= 100 and position2!=100:
            input(f"Player {turn}, press Enter to roll the dice")
            if turn ==1:
                position1 = self.move_player(position1)
                print("Player 1 current postion:", position1)
                print("---------------------------------------------")
                turn = 2
            else:

                position2 = self.move_player(position2)
                print("Player 2 current postion:", position2)
                print("---------------------------------------------")
                turn =1
            
        if position1 == 100:
            print("Hurray, Player 1 you won the game. Congratulations")
        else:
            print("Hurray, Player 2 you won the game. Congratulations")


game = SnakesAndLader()

#game.play_now()     
game.play_now_for_two()
        

