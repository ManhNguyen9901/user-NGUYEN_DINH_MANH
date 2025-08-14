from Quiz import Quiz
questions = [
    "Cau 1 Nguyen DInh Manh Sinh nam nao?\nA.2006\nB.2007\nC.2008\nD.2009",
    "Cau 2 Nguyen Dinh Manh Sinh sinh ra o dau?\nA.Ha Noi\nB.Ha Tinh\nC.Ha Giang\nD.Ha Nam",
    "Cau 3 Nguyen Dinh Manh Sinh hoc lop may?\nA. 10\nB.11\nC.12\nD.9",
]

quizzes = [
    Quiz(questions[0], answer="A"),
    Quiz(questions[1], answer="A"),
    Quiz(questions[2], answer="C"),

]

def run_quiz(quizzes):
    score = 0
    for quiz in quizzes:
        print(quiz.question)
        user_input = input("Nhap dap an cua ban: ")
        if user_input == quiz.answer:
            score += 1
        print(f"\n ---> Diem so cua ban la {score}/{len(quizzes)} cau hoi.\n")

run_quiz(quizzes)