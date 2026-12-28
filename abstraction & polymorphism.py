class india():
    def capital(self):
        print("the capital of INDIA is NEW DELHI")

    def language(self):
        print("we usually say HINDI ")

    def type(self):
        print("India is devloping")


class usa():
    def capital(self):
        print("washington D.C is capital of USA")

    def language(self):
        print("people usually say ENGLISH here")

    def type(self):
        print("USA is a developed country")

obj_india = india()
obj_usa = usa()

for country in (obj_india,obj_usa):
    country.capital()
    country.language()
    country.type()