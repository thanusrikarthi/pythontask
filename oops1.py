class library:
    def __init__ (self,book_name,author,available_copies):
        self.___book_name=book_name
        self.__author=author
        self.__available_copies=available_copies

    def borrow_book(self):
        if self.__available_copies > 0:
            self.__available_copies-=1  
            print("Book issued sucessfully")  
        else:
            print("Sorry! No copies available")

    def return_book(self):
        self.__available_copies+=1
        print("Book returned sucessfully!")

    def get_available_copies(self):
        return self.__available_copies            

    
book1 = library("Python Basics", "John", 2)
print("Available copies:", book1.get_available_copies())

book1.borrow_book()
print("Available copies:", book1.get_available_copies())

book1.return_book()
print("Available copies: ", book1.get_available_copies())



