gastos_joao = [float(input("valor 1 joao: ")), float (input ("valor 2 joao:"))]
gastos_pedro = [float(input("valor 1 pedro: ")), float (input ("valor 2 pedro:"))]


somajoao = 0
for gasto_joao in gastos_joao:
    somajoao += gasto_joao

somapedro = 0
for gasto_pedro in gastos_pedro:
    somapedro += gasto_pedro



if somapedro > somajoao:
    print (f"pedro gastou mais que joao","pedro:", (somapedro), "joao:", (somajoao))
elif somapedro < somajoao:
        print (f"joao gastou mais que pedro","joao:", (somajoao), "pedro", (somapedro))
else:
     print ("ambos gastaram o mesmo valor")


#today i created a program that calculates who spent more money, its simple: the user needs to input the expenses
#for each person they want to compare, and the program will adds up all the values and returns a presonalized message saying who spent more
# i used lists, the sum, fucntion, print, and conditional statements, as like if elif and else. 
