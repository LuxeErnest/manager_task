
from tasks_manager import user_input


expenses    =  []
income      =  []
history     =  []
coat        =  0
user_input  =  0 
categories    =   {
    'еда'           :[],
    'транспорт'     :[],
    'развлечения'   :[],
    'техника'       :[],
    'коммуналка'    :[],
    'одоровье'      :[],
    'дрдежда'        :[],
    'зугое'        :[]
}


statistic = {
    'incoming':   income,
    'expensis':   expenses,
    'operations': coat,
    'categories':  categories
}


def show_menu():
    print(f"""
    {"="*40}
    Здравствуйте, выбирите действие:
    1. 💰 Добавление доход
    2. 💸 Добавить расход
    3. 📊 Просмотр истории операций
    4. 📈 Статистика и отчеты
    5. 💾 Сохранение данных
    0. Выход
    {"="*40}
    """)


#def add_income():
#    print("""
#    1. Добавить запись о расходе
#    2. добавить запись о доходе
#    """)
#    choice = input()
#    if choice == 1:
#        plus = input()
#        history.append(plus)
#        income.append(plus)
#        statistic['incoming'] += plus
#
#
#def add_expense:
#    minus = input()
#    history.append("-", minus)
#    expenses.append(minus)
#    statistic['expensis'] -= minus 
#
#
#def history:
#    for operation in history:
#        print(operation)
#def finance:
#
#def statistic: 
#    print(statistic)
#def data_save:
#
while not exit_programm:
    show_menu()
    if user_input == 1:
        add_income()

     elif user_input == 2:
        add_expense()

    elif user_input == 3:
        history()
    elif user_input == 4:
        statistic()
    elif user_input == 5:

    elif user_input == 0:

    