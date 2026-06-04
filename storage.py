import json, os 
DB_FILE = "books.json" 
def load_books(): 
    if not os.path.exists(DB_FILE): return [] 
    try: 
        with open(DB_FILE, 'r', encoding='utf-8') as f: return json.load(f) 
    except: return [] 
def save_books(books): 
    with open(DB_FILE, 'w', encoding='utf-8') as f: json.dump(books, f, indent=4, ensure_ascii=False) 
def add_book_to_storage(book_dict): 
    books = load_books() 
    if any(b['title'].lower() == book_dict['title'].lower() and b['author'].lower() == book_dict['author'].lower() for b in books): return False 
    books.append(book_dict) 
    save_books(books) 
    return True 
def delete_book(title): 
    books = load_books() 
    new_books = [b for b in books if b['title'].lower() != title.lower()] 
        save_books(new_books); return True 
    return False 
