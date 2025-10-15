import ollama
from glob import glob
import os

def choosePlayer():
    ans = '0'
    while ans > '3' or ans < '1':
        ans = input('Which folder do you want to pull the tracks from? (type the number)\n1. Player 1\n2. Player 2\n3. Player 3\n')

    if ans == '1':
        folder = 'Player 1'
    elif ans == '2':
        folder = 'Player 2'
    else:
        folder = 'Player 3'

    return folder


path = ''
muSet = '\n'

path = path+choosePlayer()

for filename in glob(os.path.join(path, '*.mp3')):
    filename = filename[filename.index('\\') + 1 :filename.index('.mp3')]
    muSet = muSet + filename + '\n'

print(muSet)

comm = ''

while comm != '0':
    comm = input('What do you want to do?\n1. Generate a new quiz (takes time)\n2. Display the current quiz\n3. Change the folder to pull the tracks from\n4. Test the current quiz (takes time)\n0. Exit\n')

    if comm == '1':
        prt = 'Generate a quiz about music. There should be 10 questions. Each question has to be numbered and contain 4 possible answers marked with letters a, b, c and d only 1 of which would be the correct one. You must also mark the correct answers for the quiz. Avoid using subjective assessments for the questions. Ask questions about the following list of tracks:' + muSet + 'Put the # symbol right before the quiz and the ^ symbol right after it ends. Don`t use symbols that can`t be imported into notepad'

        print(prt)

        response = ollama.generate(model='deepseek-r1:14b', prompt=prt)

        f = open('quiz.txt', 'w')

        rstr = response['response']

        print(rstr)

        rstr = rstr[rstr.index('</think>'):]

        rstr = rstr[rstr.index('#'):rstr.index('^')]

        f.write(rstr)
        f.close()

    elif comm == '2':
        f = open('quiz.txt', 'r')
        print(f.read())
        f.close()

    elif comm == '3':
        path = ''
        muSet = '\n'

        path = path + choosePlayer()

        for filename in glob(os.path.join(path, '*.mp3')):
            filename = filename[filename.index('\\') + 1:filename.index('.mp3')]
            muSet = muSet + filename + '\n'

        print(muSet)

    elif comm == '4':
        f = open('quiz.txt', 'r')

        prompt2 = 'You`re given a quiz with 10 questions. You`re to rate each question by following criteria.\n1. The question is present in the first place\n2. The question is based on music\n3. The question is written without subjective descriptions affecting the answer (like "Dramatic" or "Energetic")\n4. The question has exactly 4 answer options\n5. Only one of the answer options is correct\n6. The question is answered correctly\nIf all the criteria are met, you`re to mark the question with ^\nIf one or more of the criteria is not met, you`re to mark the question with #\nDon`t use the symbols ^ and # anywhere else\n' + f.read()

        print(prompt2)

        response = ollama.generate(model='deepseek-r1:14b', prompt=prompt2)

        rstr = response['response']

        print(rstr)

        accuracy = rstr[rstr.index("</think>"):]

        c = 0
        w = 0

        while c + w < 10:
            if accuracy.find('^') > -1 and (accuracy.find('^') < accuracy.find('#') or accuracy.find('#') == -1):
                c += 1
                accuracy = accuracy[accuracy.index('^') + 1:]
            elif accuracy.find('#') > -1 and (accuracy.find('#') < accuracy.find('^') or accuracy.find('^') == -1):
                w += 1
                accuracy = accuracy[accuracy.index('#') + 1:]

        print('Accuracy is ', c / (c + w) * 100, '%', sep='')


print('See you next time!')