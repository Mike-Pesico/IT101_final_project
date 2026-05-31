# Jeopardy Categories and Questions
jeopardy_board = {
    "Science": {
        100: ("What planet is known as the Red Planet?", "mars"),
        200: ("What gas do plants absorb from the atmosphere?", "carbon dioxide"),
        300: ("What is the chemical symbol for water?", "h2o"),
    },
    "History": {
        100: ("Who was the first President of the United States?", "george washington"),
        200: ("What year did World War II end?", "1945"),
        300: ("What ancient civilization built the pyramids?", "egyptians"),
    },
    "Gaming": {
        100: ("What company created Minecraft?", "mojang"),
        200: ("What is the name of Mario's brother?", "luigi"),
        300: ("Which Pokémon is known as the Electric Mouse Pokémon?", "pikachu"),
    }
}

score = 0
used_questions = []


def display_board():
    print("\n===== JEOPARDY BOARD =====")
    for category, questions in jeopardy_board.items():
        print(f"\n{category}")
        for value in questions:
            if (category, value) in used_questions:
                print(f"  {value}: DONE")
            else:
                print(f"  {value}")
    print("==========================\n")


def ask_question(category, value):
    global score
    # score variable from outer scope is used

    question, answer = jeopardy_board[category][value]

    print(f"\nFor {value} points:")
    print(question)

    user_answer = input("Your answer: ").strip().lower()

    if user_answer == answer.lower():
        print("Correct!")
        score += value
    else:
        print(f"Wrong! The correct answer was: {answer.title()}")
        score -= value

    used_questions.append((category, value))


while True:
    display_board()
    print(f"Current Score: {score}")

    if len(used_questions) == 9:
        print("\nAll questions completed!")
        break

    category = input("Choose a category: ").strip().title()

    if category not in jeopardy_board:
        print("Invalid category.")
        continue

    value_input = input("Choose a point value: ").strip()

    if not value_input.isdigit():
        print("Please enter a valid number.")
        continue

    value = int(value_input)

    if value not in jeopardy_board[category]:
        print("Invalid point value.")
        continue

    if (category, value) in used_questions:
        print("That question has already been used.")
        continue

    ask_question(category, value)

print(f"\nFinal Score: {score}")

if score > 0:
    print("Great job!")
elif score < 0:
    print("Better luck next time!")
else:
    print("Not bad!")
