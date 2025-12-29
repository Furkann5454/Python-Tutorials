from question import Question

class Quiz:
    def __init__(self,questions):
        self.questions = questions
        self.score = 0
        self.questionIndex = 0
    def getquestion(self):
        return self.questions[self.questionIndex]
    
    def displayquestion(self):
        question = self.getquestion()
        print(f"\nSoru {self.questionIndex + 1}: {question.text}")
        letters = ["A", "B", "C", "D"]
        for i,choice in enumerate(question.choices):
            print(f"{letters[i]}. {choice}")
        
        answer = input("Cevabinizi girin (A, B, C, D): ").upper()
        
        if answer in letters:
            index = letters.index(answer)  # A→0, B→1, C→2, D→3
            guess = question.choices[index]

            if question.checkAnswer(guess) == "Doğru cevap":
                self.score += 1
                print("✅ Doğru!")
            else:
                print("❌ Yanliş!")
        else:
            print("Geçersiz seçim yaptiniz, lütfen A–D arasinda girin.")
        
        self.questionIndex += 1