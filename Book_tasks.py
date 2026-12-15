class Library:
    def __init__(self,__book_name,__author,__available_copies):
        self.__book_name=__book_name
        self.__author=__author
        self.__available_copies=__available_copies

    def borrow_book(self):
        if self.__available_copies>0:
            self. __available_copies -=1
            print("Book borrowed successfully")
        else:
            print("No copies available")
    def return_book(self):
        self.__available_copies +=1
        print("Book returned  successfully")
    def get_copies(self):
        return self.__available_copies
    
c1=Library("Thirukural","Thiruvaluvar",25)

c1.borrow_book()
print("Available copies:", c1.get_copies())

c1.return_book()
print("Available copies:", c1.get_copies())