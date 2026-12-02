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
