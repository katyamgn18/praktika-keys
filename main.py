import storage, stats 
from models import Book 
def main(): 
    while True: 
        print("\n1. Добавить | 2. Список | 3. Средний балл | 4. Авторы | 5. Удалить | 6. Выход") 
        choice = input("Выбор: ") 
        if choice == '1': 
            b = Book(input("Автор: "), input("Название: "), input("Оценка (1-5): "), input("Дата: ")) 
            print("Добавлено!" if storage.add_book_to_storage(b.to_dict()) else "Ошибка: Дубликат!") 
        elif choice == '2': 
            for b in storage.load_books(): print(f"{b['author']} - {b['title']} ({b['rating']})") 
        elif choice == '3': 
            print(f"Средний балл: {stats.calculate_average_rating(storage.load_books())}") 
        elif choice == '4': 
            for auth, count in stats.get_author_statistics(storage.load_books()).items(): print(f"{auth}: {count}") 
        elif choice == '5': 
            print("Удалено" if storage.delete_book(input("Название: ")) else "Не найдено") 
        elif choice == '6': break 
if __name__ == '__main__': main() 
