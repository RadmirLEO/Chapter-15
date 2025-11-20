import os
print("Привет! Эта программа показывает описание тем")

while True:
    print("\n" + "="*30)
    print("Выбери тему:")
    print("1 - Программы и процессы")
    print("2 - Автоматизация команд")
    print("3 - Другие вспомогательные методы для команд") 
    print("4 - Конкурентность")
    print("0 - Выйти из программы")
    
    ch = input("\nТвой выбор: ")
    
    if ch == "0":
        print("Пока!")
        break
    elif ch == "1":
        print("\nsubprocess, multiprocessing, terminate, Получаем системную информацию, psutil")
    elif ch == "2":
        print("\nInvoke") 
    elif ch == "3":
        print("\nДругие вспомогательные методы для команд")
    elif ch == "4":
        print("\nОчереди, Процессы, Потоки, Concurrent.futures, twisted, asyncioo, Redis1")
    else:
        ch("Ошибка! Выбери номер от 1 до 4")