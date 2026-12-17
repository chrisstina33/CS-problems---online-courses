my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
frecventa=[0]*10 #fac un vector de frecventa cu 10 pozitii, si va avea 0 pe toate pozitiile apoi 1 cand gaseste aparitia unui nr
rez=[]

for number in my_list:
    if frecventa[number]==0: #suntem la prima aparitie
        rez.append(number) #bagam nr in vector/lista folosind functia append
        frecventa[number]=1 #setam ca si cand deja l-am fi intalnit
print("The list with unique elements only:")
print(rez)

