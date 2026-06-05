"""
Лабораторна робота №1
Дисципліна: Основи програмної інженерії
Автор: Курка Євген
Група: ПЗПІз-25-1

Програма демонструє перші функції навчального проєкту:
- виведення інформації про проєкт;
- перевірку коректності назви завдання;
- формування простого списку задач;
- AI-згенеровану функцію перевірки парності числа.
"""


def show_project_info():
    """Виводить основну інформацію про навчальний проєкт."""
    print("Назва проєкту: BSE LR1 Project")
    print("Автор: Курка Євген")
    print("Група: ПЗПІз-25-1")
    print("Мета: демонстрація роботи з VS Code, Git, GitHub та AI-асистентом")


def is_valid_task_name(task_name):
    """
    Перевіряє, чи коректно введена назва завдання.

    Назва вважається коректною, якщо:
    - вона не порожня;
    - містить не менше 3 символів.
    """
    return isinstance(task_name, str) and len(task_name.strip()) >= 3


def create_task_list():
    """Створює список базових задач для лабораторної роботи."""
    tasks = [
        "Встановити та налаштувати Visual Studio Code",
        "Налаштувати Git",
        "Створити репозиторій на GitHub",
        "Додати README.md та .gitignore",
        "Створити гілку feature/add-main-code",
        "Оформити Pull Request",
        "Додати AI-згенеровану функцію",
    ]

    return tasks


# Функція, яка перевіряє, чи є число парним
def is_even(number):
    """Повертає True, якщо число парне, і False, якщо непарне."""
    return number % 2 == 0


def main():
    """Головна функція програми."""
    show_project_info()

    print("\nСписок задач лабораторної роботи:")
    tasks = create_task_list()

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

    print("\nПеревірка назви завдання:")
    task_name = "GitHub repository"
    print(f"Назва: {task_name}")
    print(f"Коректна назва: {is_valid_task_name(task_name)}")

    print("\nПеревірка AI-згенерованої функції:")
    number = 8
    print(f"Число {number} парне: {is_even(number)}")


if __name__ == "__main__":
    main()