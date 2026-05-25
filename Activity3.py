class Germany():
    def capital(self):
        print("The capital of Germany is Berlin")
    def language(self):
        print("The language of Germany is Deutsch")
    def type(self):
        print("Germany is a developed country")

class Bangladesh():
    def capital(self):
        print("The capital of Bangladesh is Dhaka")
    def language(self):
        print("The language of Bangladesh is Bangla")
    def type(self):
        print("Bangladesh is a developing country")

obj_germany = Germany()
obj_bangladesh = Bangladesh()

for country in (obj_germany, obj_bangladesh):
    country.capital()
    country.language()
    country.type()