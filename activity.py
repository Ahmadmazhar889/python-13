class employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def __del__(self):
        print("Destructor called, Employee deleted.")

emp1=employee("John",101)
print("The name of the employee is:",emp1.name)
print("The ID of the employee is:",emp1.id)
del emp1

class library:
    def __init__(self,list1,name):
        self.list1=list1
        self.name=name
        self.lenddict={}
    def displaybook(self):
        print("We have the following books in our library:")
        for book in self.list1:
            print(book)
    def lendbook(self,user,book):
        if book not in self.lenddict.keys():
            self.lenddict.update({book:user})
            print("Lender-Book database has been updated. You can take the book now.")
        else:
            print("Book is already issued")
    def addbook(self,book):
        self.list1.append(book)
        print("Book has been added to the book list.")
    def returnbook(self,book):
        self.lenddict.pop(book)
        print("Book has been returned.")

books=library(["Python","Rich Dad Poor Dad","Harry Potter","C++ Basics"],"Code Library")
while(True):
    print("Enter your choice:")
    print("1. Display Books")
    print("2. Lend a Book")
    print("3. Add a Book")
    print("4. Return a Book")
    user_choice=int(input())
    if user_choice==1:
        books.displaybook()
    elif user_choice==2:
        book=input("Enter the name of the book you want to lend:")
        user=input("Enter your name:")
        books.lendbook(user,book)
    elif user_choice==3:
        book=input("Enter the name of the book you want to add:")
        books.addbook(book)
    elif user_choice==4:
        book=input("Enter the name of the book you want to return:")
        books.returnbook(book)
    else:
        print("Invalid choice!")
    print("Press q to quit and c to continue")
    user_choice2=""
    while(user_choice2!="c" and user_choice2!="q"):
        user_choice2=input()
        if user_choice2=="q":
            exit()
        elif user_choice2=="c":
            continue


