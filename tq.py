km = int(input("Сколько км ехать? "))
time = input("Время суток (день/ночь): ")
price = 500 + km*150
if time == "ночь":
    price += 400
elif time == "день":
    pass
else:
     price == 500 + km*150
print(price)
