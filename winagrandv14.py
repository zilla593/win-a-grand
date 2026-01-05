import random
import json

# Function to save the leaderboard to a file
def save_leaderboard(leaderboard, file_name):
    with open(file_name, 'w') as file:#this will create a new file or overwrite an existing one
        json.dump(leaderboard, file)#this will save the leaderboard to a file in JSON format

# Function to load the leaderboard from a file
def load_leaderboard(file_name):#this will load the leaderboard from a file
    try:
        with open(file_name, 'r') as file:#this will open the file in read mode
            return json.load(file)#this will load the leaderboard from the file in JSON format
    except FileNotFoundError:#this will handle the case where the file does not exist
        return []#this will return an empty list if the file does not exist

# Function to add a new score to the leaderboard
def add_score(leaderboard, player_name, player_score):#this will add a new score to the leaderboard
    leaderboard.append({"name": player_name, "score": player_score})#this will append a new score to the leaderboard
    leaderboard = sorted(leaderboard, key=lambda x: x["score"], reverse=True)[:5]#this will sort the leaderboard by score in descending order and keep only the top 5 scores
    save_leaderboard(leaderboard, "leaderboard.json")#this will save the updated leaderboard to a file
    return leaderboard#this will return the updated leaderboard

# Function to display the leaderboard
def display_leaderboard():
    leaderboard = load_leaderboard("leaderboard.json")#this will load the leaderboard from a file
    if leaderboard:#this will check if the leaderboard is not empty
        leaderboard = sorted(leaderboard, key=lambda x: x["score"], reverse=True)[:5]#this will sort the leaderboard by score in descending order and keep only the top 5 scores
    else:
        leaderboard = []#this will return an empty list if the file does not exist
    if leaderboard:#this will check if the leaderboard is not empty
        print("\n=== Top 5 Leaderboard ===")#this will print the top 5 leaderboard
        for i, player in enumerate(leaderboard):#this will enumerate the leaderboard
            print(f"{i + 1}. {player['name']} - {player['score']}")#this will print the player name and score
    else:
        print("\nNo scores yet! Be the first to play.")#this will print a message if the leaderboard is empty

# Lifeline Functions
def ask_virtual_audience():#this will ask the virtual audience for help
    votes = {'a': random.randint(0, 100), 'b': random.randint(0, 100), 'c': random.randint(0, 100), 'd': random.randint(0, 100)}#this will create a dictionary with random votes for each option
    # Ensure the total votes are 100
    total_votes = sum(votes.values())#this will calculate the total votes
    for key in votes:
        votes[key] = int((votes[key] / total_votes) * 100)#this will convert the votes to percentage format
    
    # Convert votes to rounded percentage format
    for key in votes:#this will loop through the votes dictionary
        votes[key] = round((votes[key] / total_votes) * 100)#this will convert the votes to percentage format
    
    print("\n=== Virtual Audience Votes ===")#this will print the virtual audience votes
    for option, percentage in votes.items():#this will loop through the votes dictionary
        print(f"Option {option.upper()}: {percentage}%")#this will print the option and percentage
    
    return votes#this will return the votes dictionary

def fifty_fifty(correct_answer):#this will remove 2 wrong answers from the options
    options = ['a', 'b', 'c', 'd']#this will create a list of options
    options.remove(correct_answer)#this will remove the correct answer from the options
    wrong_answers = random.sample(options, 2)#this will randomly select 2 wrong answers from the options
    return wrong_answers#this will return the wrong answers

def phone_a_friend():#this will ask a friend for help
    options = ['a', 'b', 'c', 'd']#this will create a list of options
    friend_answer = random.choice(options)#this will randomly select an option from the options
    return friend_answer#this will return the friend's answer

# Question Functions
def question_1():
    print("Question 1: What is the capital of France?")
    print("a) Paris")
    print("b) London")
    print("c) Berlin")
    print("d) Rome")

def question_2():
    print("Question 2: Who wrote the novel Of Mice and Men?")
    print("a) Charles Dickens")
    print("b) George Orwell")
    print("c) Berlie Doherty")
    print("d) John Steinbeck")

def question_3():
    print("Question 3: What is the correct term for a group of gorillas?")
    print("a) Pack")
    print("b) Herd")
    print("c) Troop")
    print("d) Flock")

def question_4():
    print("Question 4: What is the periodic table symbol for Gold?")
    print("a) Au")
    print("b) Ag")
    print("c) Ir")
    print("d) Pl")

def question_5():
    print("Question 5: On what continent is the country of Cambodia?")
    print("a) Africa")
    print("b) South America")
    print("c) Australia")
    print("d) Asia")

def question_6():
    print("Question 6: Who Directed the Film Back To The Future?")
    print("a) Steven Spielberg")
    print("b) George Lucas")
    print("c) Robert Zemeckis")
    print("d) James Cameron")

def question_7():
    print("Question 7: Who discovered penicillin?")
    print("a) Alexander Fleming")
    print("b) Corwin Hansch")
    print("c) Harmon Northrop Morse")
    print("d) Friedrich Wilhelm Serturner")

def question_8():
    print("Question 8: Who won the 1982 football world cup?")
    print("a) Brazil")
    print("b) Italy")
    print("c) Argentina")
    print("d) Uruguay")

def question_9():
    print("Question 9: What year did Apple release the first iPhone?")
    print("a) 2006")
    print("b) 2007")
    print("c) 2008")
    print("d) 2009")

def question_10():
    print("Congrats you are 1 question away from a Grand!")
    print("Question: In what year did the Blackpool Tower open to the public for the first time?")
    print("a) 1903")
    print("b) 1953")
    print("c) 1926")
    print("d) 1894")

# Intro function for the game
def game_intro():
    print("Welcome to Win A Grand! The quiz game where you can win £1000!")
    print("You will be asked 10 questions. Get all of them right and you will win £1000.")
    print("If you get a question wrong, you will go home with the amount of money you have won so far.")
    print("You also have 3 lifeline choices: 50/50, Phone a friend, and Ask the virtual audience.")
    print("Each lifeline can only be used once.")
    print("Good luck!")

# End game function
def end_game():#this will end the game
    print("Thank you for playing! Goodbye!")#this will print a goodbye message
    display_leaderboard()#this will display the leaderboard
    end_game()#this will end the game

# Main function to control the game flow
def play_game():
    questions = [
        (question_1, "a"),
        (question_2, "d"),
        (question_3, "c"),
        (question_4, "a"),
        (question_5, "d"),
        (question_6, "c"),
        (question_7, "a"),
        (question_8, "b"),
        (question_9, "b"),
        (question_10, "d"),
    ] 
    
    lifelines = 3
    used_lifelines = {'50/50': False, 'phone_a_friend': False, 'ask_virtual_audience': False}
    prize_money = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
    
    player_name = input("Enter your player name: ") # Get player name
    
    for i in range(len(questions)):# Loop through the questions
        questions[i][0]()
        correct_answer = questions[i][1]
        
        if lifelines > 0:
            print("\nIf you need help, choose 'E' to use a lifeline.")
        
        while True:
            answer = input("Choose your answer by typing (a, b, c, d) or 'E' for lifeline: ").lower()
            
            if answer == 'e':  # Lifeline selection, accepts both 'E' and 'e'
                if lifelines > 0:
                    print("Available lifelines:")
                    if not used_lifelines['50/50']:
                        print("1. 50/50")
                    if not used_lifelines['phone_a_friend']:
                        print("2. Phone a friend")
                    if not used_lifelines['ask_virtual_audience']:
                        print("3. Ask the virtual audience")
                    
                    lifeline_choice = input("Choose a lifeline (1, 2, or 3): ")
                    
                    if lifeline_choice == "1" and not used_lifelines['50/50']:
                        wrong_answers = fifty_fifty(correct_answer)
                        print(f"50/50 used. The wrong answers removed are: {wrong_answers}")
                        used_lifelines['50/50'] = True
                        lifelines -= 1
                    elif lifeline_choice == "2" and not used_lifelines['phone_a_friend']:
                        friend_answer = phone_a_friend()
                        print(f"Your friend thinks the correct answer is: {friend_answer}")
                        used_lifelines['phone_a_friend'] = True
                        lifelines -= 1
                    elif lifeline_choice == "3" and not used_lifelines['ask_virtual_audience']:
                        votes = ask_virtual_audience()
                        print(f"Virtual audience votes: {votes}")
                        used_lifelines['ask_virtual_audience'] = True
                        lifelines -= 1
                    else:
                        print("Invalid choice or lifeline already used.")
                else:
                    print("No lifelines remaining!")
            elif answer in ['a', 'b', 'c', 'd']:
                if answer == correct_answer:
                    print(f"Correct! You have £{prize_money[i]}.")
                    break
                else:
                    print(f"That is the wrong answer. You go home with £{prize_money[i-1] if i > 0 else 0}.")
                    leaderboard = load_leaderboard("leaderboard.json")
                    leaderboard = add_score(leaderboard, player_name, prize_money[i-1] if i > 0 else 0)
                    restart = input("Do you want to start again? (yes/no): ").lower()
                    if restart in ["yes", "y"]:
                        print("Game restarted")
                        play_game()
                    else:
                        end_game()
                    return
            else:
                print("Invalid input. Please type 'a', 'b', 'c', 'd', or 'E'.")
    
    print(f"Congratulations {player_name}! You answered all questions correctly and won £1000!")
    leaderboard = load_leaderboard("leaderboard.json")
    leaderboard = add_score
    # Start the game
game_intro()
play_game()
