from question import Question
from quiz import Quiz

# Soruları burada oluşturuyoruz (Senin kodunda eksik olan kısım burasıydı)
q1 = Question("En iyi programlama dili hangisidir?", ["C#", "Python", "Java", "Dart"], "Python")
q2 = Question("En popüler web framework'ü hangisidir?", ["Django", "Flask", "React", "Angular"], "Django")
q3 = Question("Hangisi bir veri yapısı değildir?", ["List", "Tuple", "Dictionary", "Loop"], "Loop")

questions_list = [q1, q2, q3]

# Quiz'i başlatıyoruz
quiz = Quiz(questions_list)

# Sorular bitene kadar döngüyü çalıştırıyoruz
print("--- QUIZ BAŞLADI ---")

while quiz.questionIndex < len(questions_list):
    quiz.displayquestion()

print(f"\nQuiz Bitti! Skorunuz: {quiz.score} / {len(questions_list)}")
