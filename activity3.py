import random
class FruitQuiz:
    def __init__(self):
        self.fruit={'apple':'red',
                     'orange':'orange',
                     'blueberry':'blue',
                     'banana':'yellow'}
    def quiz(self):
        while(True):
            fruit,color=random.choice(list(self.fruit.items()))
            print("What is the color if {}".format(fruit))
            user_answer=input()
            if(user_answer.lower()==color):
                print("Correct Answer")
            else:
                print("Incorrect Answer")
            option=int(input("Enter 0 if you want to play again, otherwise, enter 1: "))
            if(option):
                break
print("Welcome to Fruit Quiz")
fq=FruitQuiz()
fq.quiz()