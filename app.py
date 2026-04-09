from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__, template_folder='template')
@app.route('/')
def home():
   return render_template('index.html')

@app.route('/test', methods=['POST'])
def test():
    data = request.json
    print(data.get('player_input'))
    user_action = data.get('player_input')
    # user_action = "rock"
    possible_actions = ["rock", "paper", "scissors"]
    computer_action = random.choice(possible_actions)
    print(f"\nYou chose {user_action}, computer chose {computer_action}.\n")

    if user_action == computer_action:
        print(f"Both players selected {user_action}. It's a tie!")
        computerChoice = user_action
        winner = 'tie'
    elif user_action == "rock":
        if computer_action == "scissors":
            print("Rock smashes scissors! You win!")
            computerChoice = computer_action
            winner = 'player'
        else:
            print("Paper covers rock! You lose.")
            computerChoice = computer_action
            winner = 'computer'
    elif user_action == "paper":
        if computer_action == "rock":
            print("Paper covers rock! You win!")
            computerChoice = computer_action
            winner = 'player'
        else:
            print("Scissors cuts paper! You lose.")
            computerChoice = computer_action
            winner = 'computer'
    elif user_action == "scissors":
        if computer_action == "paper":
            print("Scissors cuts paper! You win!")
            computerChoice = computer_action
            winner = 'player'
        else:
            print("Rock smashes scissors! You lose.")
            computerChoice = computer_action
            winner = 'computer'
    return {'computerChoice': computerChoice, 'winner': winner}
#    return 'hello'

if __name__ == '__main__':
   app.run()

   