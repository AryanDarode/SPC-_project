import random
import pyttsx3
engine = pyttsx3.init()

# User input
name = input("Enter your name :- ")
engine.say(f"player name is {name}!!")
engine.say("Thanks For Entering name!!")

engine.say("Game has started\nStone,Paper,Scissor")
engine.runAndWait()

while True:
    computer = random.choice(['s','p','c'])
    user = input("Enter your choice (Stone/Paper/Scissor): ").lower()

    userdict = {"stone": "s", "paper": "p", "scissor": "c"}
    reverseDict = {"s": "Stone", "p": "Paper", "c": "Scissor"}

    # Scoreboard
    user_score = 0
    computer_score = 0
    draws = 0
    # Converting user input to single letter
    you = userdict.get(user)

# Check valid input
    if you is None:
        engine.say("Invalid input. Please try again.")
        print("Invalid input! Please enter Stone, Paper or Scissor.")
        
        engine.runAndWait()
        exit()
    
    print(f"Opponent chose :- {reverseDict[you]}")
    print(f"Computer chose :- {reverseDict[computer]}")

    # Game logic
    if (computer == you):

        print("It's a Draw!")
        engine.say("It's a Draw!,Please try Again")
        engine.runAndWait()
        draws += 1      
    else:
        if (computer == "s" and you == "p"):
            
            print(f"Congratulation {name}!!.You won this round!!")
            engine.say(f"Congratulation {name}!!.You won this round!!")
        elif (computer == "s" and you == "p") or \
            engine.say(computer == "p" and you == "c") or \
            (computer == "c" and you == "s"):
            
            print("Result: You Win!")
            engine.say(f"Congratulation {name}!!.You won this round!!")
            user_score += 1
        else:
            
            print("Result: You Lose!")
            engine.say(f"Ooh {name}.You lose this round")
            computer_score += 1
            
    print("Scoreboard:")
    
    engine.say(f"Score is. {name} {user_score}. Computer {computer_score}. Draws {draws}..  {name} do you want to play again? (yes/no): ")
    print(f"{name}: {user_score} | Computer: {computer_score} | Draws: {draws}")
    # Play again?

    again = input(f"\n{name} do you want to play again? (yes/no): ").lower()
    if again not in ["yes", "y"]:
        
        print(f"Thanks for playing {name}!\nHave a Good Day.")   
        engine.say(f"Thanks for playing. Goodbye {name}")