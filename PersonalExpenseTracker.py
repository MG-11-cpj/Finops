import json
from datetime import datetime as dt
expenses=[]
print('------------------------------------------PERSONAL EXPENSE TRACKER---------------------------')
def list_of_features():
    print('------------------------------------------LIST OF FEATURES-----------------------------------')
    print('Main Method')
    print('1.Add a new expense details')
    print('2.Update the expense amount')
    print('3.Delete an expense')
    print('4.View the list of expenses')
    print('5.Calculate total expenditure')
    print('6.Filter Expenses by name')
    print('7.Filter Expenses by category')
    print('8.Store the expense details to a file')
    print('9.Read the expense details from file')
    print('10.Exit the program')
    print('Choose one of the listed tasks to execute:')
    print('---------------------------------------------------------------------------------------------')
def calculateIndex(pair): 
    
    for var,data in enumerate(expenses):
        if data['expenseNo']==pair:
            return var
            break
        else:
            continue
    else:
        return -1
def addExpenses(expenseNo,name,amount,category):
    current=dt.now().strftime('%Y-%m-%d %H:%M:%S')
    data={'expenseNo':expenseNo,
          'name':name,
          'amount':amount, 
          'category':category,
          'date':current
          }
    expenses.append(data)
    print('Expense details added successfully.')
    print('---------------------------------------------------------------------------------------------')
def updateExpenses(expenseIndex,name):
    if expenseIndex<0 or expenseIndex>len(expenses):
        print('Invalid Index Number!!')
        print('--------------------------------------------------------------------------------------------')
    else:
        if expenses[expenseIndex]['name']==name:
            while True:
                try:
                    amount=float(input('Enter new expense amount:'))
                    break
                except ValueError:
                    print('Invalid input!! , enter value of type float.')
            expenses[expenseIndex]['amount']=amount
            print(f'The amount of {name} is updated to {amount}.')
            print('---------------------------------------------------------------------------------------------')
        else:
            print(f'Expense name {name} does not exist.')
            print('---------------------------------------------------------------------------------------------')
def removeExpenses(expenseIndex):
    if expenseIndex<0 or expenseIndex>len(expenses):
        print(f'Invalid Index Number!!, the expenseNo does not exist.')
        print('---------------------------------------------------------------------------------------------')
    else:
        delete=expenses.pop(expenseIndex)
        print(f'Expense No-{delete['expenseNo']} item deleted.')  
        print('---------------------------------------------------------------------------------------------')
def viewExpenses():
    if not expenses:
        print('There is no expenses added in the list.') 
        print('---------------------------------------------------------------------------------------------')
    else:
        print('The list of expenses are-')
        for i,data in enumerate(expenses,start=1):
            print(i,f"expenseNo-{data['expenseNo']}\t name-{data['name']}\t amount-{data['amount']}\t category-{data['category']}\t date-{data['date']}")
    print('---------------------------------------------------------------------------------------------')
def totalExpenditure():
    total=0
    amount=[var for data in expenses for var in data if var.startswith('a')]
    for var in expenses:
        for key,value in var.items():
            if key in amount:
                    total+=value
    print(f'Total expenditure of the person-{total}')
    print('---------------------------------------------------------------------------------------------')
    return
def expensesByName(expense_name):
    name=expense_name.lower()
    filtered=[expense for expense in expenses if expense['name']==name]
    if filtered==[]:
        print(f'No expense exist of name-{name}')
        print('---------------------------------------------------------------------------------------------')
    else:
        print('The filtered expense details by name are-')
        for i in filtered:
            print(i)
        print('---------------------------------------------------------------------------------------------')
    return
def expensesByCategory(category):
    name=category.lower()
    filtered=[var for var in expenses if var['category']==name]
    if filtered==[]:
        print(f'No expense exist of category-{category}')
        print('---------------------------------------------------------------------------------------------')
    else:
        print('The filtered expense details by category are-')
        for i in filtered:
            print(i)
        print('---------------------------------------------------------------------------------------------')
    return

def storeDataToFile(filename):
    try:
        with open(filename,'w') as file:
            json.dump(expenses,file)
        print(f"The details of expenses is stored to file {filename}")
        print('---------------------------------------------------------------------------------------------')
    except FileNotFoundError:
        print(f'File {filename} is not found.')
        print('---------------------------------------------------------------------------------------------')
def readDataFromFile(filename):
    try:
        with open(filename,'r') as file:
            data=json.load(file)
            print(data)
        print(f'Data is successfully read from the file {filename}.')
        print('---------------------------------------------------------------------------------------------')
    except FileNotFoundError:
        print(f'File {filename} is not found.')
        print('---------------------------------------------------------------------------------------------')
if __name__=="__main__":
    while True:
        list_of_features()
        choice=input('Enter the choice from above list:')
        if choice=="1":
            while True:
                try:
                    id=int(input('Enter the expense no:'))
                    break
                except ValueError:
                    print('Invalid input!!, enter value of int type.')
            name=input('Enter the expense name:')
            while True:
                try:
                    amount=float(input('Enter the amount:'))
                    break
                except ValueError:
                    print('Invalid input!!, enter value of float type.')
            category=input('Enter the category:')
            addExpenses(id,name,amount,category)
        elif choice=="2":
            while True:
                try:
                    pair=int(input('Enter the expense no:'))
                    break
                except ValueError:
                    print('Invalid input!!, enter value of int type.')
            index=calculateIndex(pair)
            name=input('Enter the expense name:').lower()
            updateExpenses(index,name)
        elif choice=="3":
            while True:
                try:
                    pair=int(input('Enter the expense no:'))
                    break
                except ValueError:
                    print('Invalid input!!, enter value of int type.')
            index=calculateIndex(pair)
            removeExpenses(index)
        elif choice=="4":
            viewExpenses()
        elif choice=="5":
            totalExpenditure()
        elif choice=="6":
            expense_name=input('Enter the expense name:')
            expensesByName(expense_name)
        elif choice=="7":
            category=input('Enter the category name:')
            expensesByCategory(category)
        elif choice=="8":
            filename=input("Enter the file name:")
            storeDataToFile(filename)
        elif choice=="9":
            filename=input("Enter the file name:")
            readDataFromFile(filename)
        elif choice=="10":
            print('--------------------------------------END OF PROGRAM-----------------------------------------')
            break
