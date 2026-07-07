from database import books_primary

# Lista contendo os dados iniciais dos livros para popular o banco
books = [
    {
        "title": "Dune",
        "author": "Frank Herbert",
        "year": 1965
    },
    {
        "title": "Foundation",
        "author": "Isaac Asimov",
        "year": 1951
    },
    {
        "title": "Neuromancer",
        "author": "William Gibson",
        "year": 1984
    },
    {
        "title": "The Hobbit",
        "author": "J. R. R. Tolkien",
        "year": 1937
    },
    {
        "title": "The Lord of the Rings",
        "author": "J. R. R. Tolkien",
        "year": 1954
    },
    {
        "title": "Fahrenheit 451",
        "author": "Ray Bradbury",
        "year": 1953
    },
    {
        "title": "Brave New World",
        "author": "Aldous Huxley",
        "year": 1932
    },
    {
        "title": "1984",
        "author": "George Orwell",
        "year": 1949
    },
    {
        "title": "The Martian",
        "author": "Andy Weir",
        "year": 2011
    },
    {
        "title": "The Name of the Wind",
        "author": "Patrick Rothfuss",
        "year": 2007
    }
]

# Limpa a coleção atual e faz a inserção em lote dos livros padrão
def seed_database():
    books_primary.delete_many({})

    result = books_primary.insert_many(books)

    print(f"{len(result.inserted_ids)} livros inseridos com sucesso.")

if __name__ == "__main__":
    seed_database()