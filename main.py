'''
failo aprasas
'''
import math
import random

from helper_functions import make_initials_v2

def say_hi():#nieko nepriima, nieko negrazina
    print("sveikuciai")

say_hi()
say_hi()
say_hi()
suapvalintas_skaicius = round(16,645)

def say_hi_to(name = ""): #priima, nieko negrazina
    print('hi',name)

say_hi_to('jonas')
say_hi_to('viktoras')
vardas = "Naglis"
say_hi_to(vardas)

print("Naglis")

say_hi_to()
range(0,30)
range(30)

def sim_pi():#nieko nepriima, grazina reiksme
    return 3.14

print(sim_pi())
print(say_hi())

def sumavimas(a,b):#priima du argumentus, grazina reiksme
    return a + b

print(sumavimas(4,38))

res = sumavimas(546,6845)
print(res)
resn2 = res * res
print(resn2)

def make_initials(name,surname):
    return name[0] + surname[0]

print(make_initials("Naglis",'Mockevicius'))

people = [
    ['Naglis','Mockevicius'],
    ['Vilius','Kasperavicius'],
    ['Jokubas','Haisenbergas'],
]
for person in people:
    print(make_initials(person[0],person[1]))

print(make_initials_v2('Naglis Lukas Mockevicius'))
print(make_initials_v2('Naglis Lukas Mockevicius',True))

def print_info(name = "",surname = "",birth_year = 0):
    print("mano vardas",name,"pavarde",surname,"gimimo metai",birth_year)

print_info("Naglis",'Mockevičius',1990)
print_info()
print_info('Naglis',1990)
print_info(name='Naglis',birth_year=1990)
print("labas","labas","labas","labas","labas","labas",sep=" =) ",end="???\n")

def generate_rnd_str(length):
  symbols = "ABCDEFGHIJKLMNOPQRSTUVWXYZ12345678901234567890"
  text = ""
  for i in range(length):
    text += symbols[random.randint(0,len(symbols) -1)]
  return text

rnd_txt = generate_rnd_str(10)
print(rnd_txt)

print("labas rytas! dirbam!")
print('padarem, valio')
print('ka tu??')
for i in range(40):
    pass
#  Parašykite funkciją, kuri skaičiuotų, ir gražintų iš kiek sveikų skaičių jos argumentas dalijasi be liekanos (išskyrus vienetą ir patį save). Pvz padavus 10 turi grąžinti 2,  o padavus 20 gražintų 4.
def dividors_count(num):
    count = 0
    for i in range(2,round(num / 2) + 1):
        if num % i == 0:
            count += 1
    return count

print(dividors_count(25))
print(dividors_count(10))

# Sugeneruokite masyvą iš 100 elementų, kurio reikšmės atsitiktiniai skaičiai nuo 33 iki 77. V
# Išrūšiuokite masyvą
# pagal daliklių be liekanos kiekį mažėjimo tvarka, panaudodami trečio uždavinio funkciją.

arr = []
for i in range(100):
    arr.append(random.randint(33,77))
print(arr)

for i in range(len(arr)):
    for a in range(len(arr)):
        if dividors_count(arr[i]) > dividors_count(arr[a]):
            temp = arr[i]
            arr[i] = arr[a]
            arr[a] = temp
print(arr)
print(dividors_count(60))
print(dividors_count(52))
print(dividors_count(47))

print('pasirink nuo 1 iki 5')
res = input()
print('zmogus pasirinko ' + res)

if res == '1':
    print('vienas')
if res == '2':
    print('du')
if res == '3':
    print('trys')
if res == '4':
    print('keturi')
if res == '5':
    print('penki')

match res:
    case '1':
        print('vienas')
    case '2':
        print('du')
    case '3':
        print('trys')
    case '4':
        print('keturi')
    case '5':
        print('penki')

student1 = [1,'Naglis1','Mockevičius',1990]
student2 = [2,'Naglis2','Mockevičius',1990]
student3 = [3,'Naglis3','Mockevičius',1990]

students = []
students.append(student1)
students.append(student2)
students.append(student3)

print(students)

for st in students:
    print(f'{st[0]}. {st[1]} {st[2]} gimes {st[3]}')

student1 = {'id':1,'first_name':'Naglis1','last_name':'Mockevičius','age':1990}
student2 = {'id':2,'first_name':'Naglis2','last_name':'Mockevičius','age':1990}
student3 = {'id':3,'first_name':'Naglis3','last_name':'Mockevičius','age':1990}

students = []
students.append(student1)
students.append(student2)
students.append(student3)

print(students)

for st in students:
    print(f'{st['id']}. {st['first_name']} {st['last_name']} gimes {st['age']}')