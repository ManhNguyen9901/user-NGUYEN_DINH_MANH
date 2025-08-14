secret_word = "python"
hint = "A programming language"
guess = ""
guess_count = 0
guess_limit = 3
print(hint)
while guess != secret_word:
    if guess_count < guess_limit:
        guess = input("ban doan day la tu gi: ")
        guess_count += 1
    else:
        print("het luot doan roi")
        break
    guess = input(" ban doan day la tu gi: ")
if guess == secret_word:
    print("ban doan dung roi")
