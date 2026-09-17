expenses = {}

def options():
    print('[1] Add expense?')
    print('[2] Update expense?')
    print('[3] Delete expense?')
    print('[4] Summary of expenses?')
    print('[5] Delete all expenses?')

def exp_amnt_desc(expenses):
    expense_num = input('Expense#: ')
    exp_worth = input('How much did you spend? __')
    exp_desc = input('Where did you spend it? __')
    print(f"{expense_num}. ${exp_worth} on {exp_desc}. ")
    expenses[expense_num] = exp_worth, exp_desc

def update_exp(expenses, expense_num):
    if expense_num not in expenses:
        print('expense does not exist')
    else: 
        print(summary_exp(expenses))
        choice = input('Which expense do you want to update: ')
        if choice == expense_num:
            attribute = ['worth', 'description']
            print(attribute[0][1])
            choice_attribute = input('Which attribute do you want to change? ')
            if choice_attribute == 'worth':
                new_worth = expenses[expense_num][0]
                worth = input('How much did you spend? ')
                new_worth += worth

                expenses[expense_num] = (
                    expenses[expense_num][0],
                    expenses[expense_num][1],
                    new_worth
                )
            else: 
                new_desc = expenses[expense_num][0]
                desc = input('Where did you spend it? __')
                new_desc += desc
            
                expenses[expense_num] = (
                    expenses[expense_num][0],
                    expenses[expense_num][1],
                    new_desc
                )
            

def delete_exp(expenses, expense_num):
    if expense_num not in expenses:
        print('Enter valid expense number: ')
    else:
        deleted = expenses.pop(expense_num)
        print(f"Expense#{deleted[0]}")

def delete_all_exp(expenses):
    if expenses == {}:
        print('No expense to delete')
    else:
        clear_all = expenses.clear()
        

def summary_exp(expenses):
    if expenses == {}:
        print('Enter expense/s first') 
    else:
        for key, value in expenses.items():
            print('Expense #', key)
            print('Expense worth: ', value[0])
            print('Expense description: ', value[1])
            print()



def expense_tracker(expenses):
    while True:
        print('=== Expense Tracker ===')
        options()
        choice = input('Enter choice: ')
        if choice == '1':
            exp_amnt_desc(expenses)
        elif choice == '2':
            id = input('Which expense do you want to update: ')
            update_exp(expenses, id)
        elif choice == '3':
            print(summary_exp(expenses))
            id = input('Which expense do you want to delete: ')
            delete_exp(expenses, id)
        elif choice == '4':
            print('---- Summary of Expenses ----')
            summary_exp(expenses)
        elif choice == '5':
            delete_all_exp(expenses)
            print('All expenses have been deleted')



expense_tracker(expenses)