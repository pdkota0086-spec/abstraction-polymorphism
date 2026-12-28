from abc import ABC
class animal(): 

    def move(self):
        pass

class horse():
    def move(self):
        print("i can run fast !")

class lion():
    def move(self):
        print("i can roar louder !")

class snake():
    def move(self):
        print("i can crawl !")

class cat():
    def move(self):
        print("i can land straight , after falling !")


h = horse()
(h.move())

l = lion()
(l.move())

s =snake()
(s.move())

c = cat()
(c.move())