#мой скрипт :)
nick = input("скажи ник: ")#скажи ник 
rang = int(input("какой ранг "))#скажи ранг
if (len(nick) < 3):
    print("слишком короткий ник")
else:
    print("норм ник")
if rang <0:
    print("такого нету пиздабол")
elif rang > 0 and rang < 10:
    print("новичок")
elif rang > 10 and rang < 50:
    print("просто игрок")
else:
    print("ай легенда!!")
#написано by Bandera 731 :p        
