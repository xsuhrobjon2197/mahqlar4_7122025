#10-misol
i = int(input("kilometr kiriting: "))

if i > 2:
    print("Piyoda yuring")
elif 2 < i < 10:
    print("Velosipedda boring")
elif 10 < i < 50:
    print("Avtobusda boring")
elif i > 50:
    print("Poyezd yoki mashinada boring")

#11-misol
i = input("Kayfiyatni kiriting: ")

if i == "hursand":
    print("Komediya ko'ring")
elif i == "xafa":
    print("Darama ko'ring yoki romantika")
elif i == "zerikdim":
    print("Jangari yoki fantastiko ko'ring")
else:
    print("Kayfiyatni aniqroq kiriting")

#12-misol
i = int(input("Elektr Kv kiriting: "))

if i < 100:
    print("to'lov: 20ming so'm")
elif 100 < i < 300:
    print("to'lov: 50ming so'm")
elif 300 < i < 500:
    print("to'lov: 100ming so'm")
elif i > 500:
    print("to'lov: 200ming so'm")
