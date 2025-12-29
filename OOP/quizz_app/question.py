class Question:
    def __init__(self,text,choices,answer):
        self.text = text
        self.choices = choices
        self.answer = answer
    def checkAnswer(self,guess):
        if guess == self.answer:
            return ("Doğru cevap")
        else:
            return ("Yanliş cevap")