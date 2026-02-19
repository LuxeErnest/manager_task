exit_program = False
tasks = []
task_id = 1

# Функции ДО цикла
def add_task():
    global tasks, task_id
    adding_task = input("введите задачу: ")
    new_task = {
        'id': task_id,
        'description': adding_task,
        'status': "не выполнено",
        'created_date': "20xx-xx-xx" 
    }
    tasks.append(new_task)
    print(f"Задача записана под номером {task_id}")
    task_id += 1

def see_task():
    if not tasks:
        print("Задач нет")
    else:
        for task in tasks:
            status_icon = "✅" if task['status'] == 'выполнено' else '☐'
            print(f"{task['id']}. {status_icon} {task['description']}")

def pin_task():
    user_pin = int(input("Введите номер задачи для отметки:"))
    if user_pin >= task_id:
        print("Такой задачи не существует")
    else:
        for task in tasks:
            if task['id'] == user_pin:
                task['status'] = 'выполнено'
                print(f"Задача '{task['description']}' отмечена выполненной!")
                break

def delete_tasks():
    user_del = int(input("Введите номер задачи для удаления:"))
    if user_del >= task_id:
        print("Такой задачи не существует")
    else:
        for i, task in enumerate(tasks):
            if task['id'] == user_del:
                deleted_task = tasks.pop(i)
                print(f"Задача '{deleted_task['description']}' была удалена!")
                break

def save_in_file():
    try:
        with open('tasks.txt', 'w', encoding='utf-8') as file:
            for task in tasks:
                file.write(f"{task['id']},{task['description']},{task['status']}\n")
        print("💾 Задачи сохранены в файл tasks.txt")
    except Exception as e:
        print(f"❌ Ошибка при сохранении: {e}")

# Основной цикл ПОСЛЕ функций
while not exit_program:
    print("\n" + "="*40)
    print("🗂️  МЕНЕДЖЕР ЗАДАЧ")
    print("="*40)

    user_input = input(
        "1 - добавление задачи\n"
        "2 - просмотр задач\n" 
        "3 - отметить о выполнении задачи\n"
        "4 - удаление задачи\n"
        "5 - сохранение в файл\n"
        "0 - выход\n"
        "Выберите действие: "
    )
    
    if user_input == "1":
        add_task()
    elif user_input == "2":
        see_task()
    elif user_input == "3":
        pin_task()
    elif user_input == "4":
        delete_tasks()
    elif user_input == "5":
        save_in_file()
    elif user_input == "0":
        print("Досвидания")
        exit_program = True