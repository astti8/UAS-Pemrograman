#stack merupakan cara kerja sebuah tumpukan data di komputer yang mengikuti aturan Last In First Out (LIFO)
#stacksingle : satu tumpukan
stack = []
stack.append(22)
stack.append(33)
stack.append(88)

top = stack.pop()
print(top)

#stackdouble : dua tumpukan 
stack1 = []
stack2 = []

def push(data):
    stack1.append(data)
    print("Memasukkan:", data)

def pop():
    if not stack2:
        while stack1:
            stack2.append(stack1.pop())
    if stack2:
        data = stack2.pop()
        print("Mengeluarkan:", data)
        return data
    else:
        print("Stack kosong")

push(10)
push(20)
push(30)
pop()  
pop()   
