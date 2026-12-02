ticket = {
    "title" : str(input("title: ")),
    "description": str(input("description: ")),
    "category": str(input("category: ")), #inicialmente assim, mas será filtrada por i.a futuramente.
    "days_open": int(input("dayus open: "))
    }



prioridade = ""
if ticket["days_open"] > 10 or ticket["category"] == "instant":
    prioridade = 'p0'

elif ticket["days_open"] >=5 and ticket["category"] == "interface":
    prioridade = 'p1'

elif ticket["days_open"] >=5:
    prioridade = 'p2'

else: 
    prioridade = 'p3'

if "bloqueio" in ticket["description"].lower():
    prioridade = 'p0'


print ("-"*15, "ticket detail", "-"*15)
print (f"title: {ticket['title']}")
print (f"description: {ticket["description"]}")
print (f"category: {ticket["category"]}")
print (f"days open: {ticket["days_open"]}")
print (f"prioridade: {prioridade}")
print ("-"*60)


# i created the basic ticket variables using a dictionary. I classified the ticket priotity  
# using if elif and else statements, based on category and days_open fields
#after that, i printed all the results with formatted output desing, using repeated symbols to create a better 
# visual layout.