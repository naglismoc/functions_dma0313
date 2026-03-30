'''
failo aprasas
'''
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
print('ka tu?')
for i in range(40):
    pass