import multiprocessing as mp

def washer(dishes, output):
    for dish in dishes:
        print('Моем', dish, 'Посуду')
        output.put(dish)

def dryer(input):
    while True:
        dish = input.get()
        print('Сушим', dish, 'посуду')
        input.task_done()

if __name__ == '__main__':
    dish_queue = mp.JoinableQueue()
    dryer_proc = mp.Process(target=dryer, args=(dish_queue,))
    dryer_proc.daemon = True
    dryer_proc.start()
    
    dishes = ['салатную', 'хлебную', 'entree', 'десертную']
    washer(dishes, dish_queue)
    dish_queue.join()