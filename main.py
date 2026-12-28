
from fastapi import FastAPI, HTTPException

app = FastAPI(title="API de Biblioteca")

# Lista de libros
libros = [
    {"id": 1, "titulo": "Cien años de soledad", "autor": "Gabriel García Márquez", "anio": 1967, "disponible": True},
    {"id": 2, "titulo": "Don Quijote de la Mancha", "autor": "Miguel de Cervantes", "anio": 1605, "disponible": False},
    {"id": 3, "titulo": "El principito", "autor": "Antoine de Saint-Exupéry", "anio": 1943, "disponible": True},
    {"id": 4, "titulo": "1984", "autor": "George Orwell", "anio": 1949, "disponible": True},
    {"id": 5, "titulo": "La Odisea", "autor": "Homero", "anio": -700, "disponible": False},
    {"id": 6, "titulo": "Orgullo y prejuicio", "autor": "Jane Austen", "anio": 1813, "disponible": True},
    {"id": 7, "titulo": "Rayuela", "autor": "Julio Cortázar", "anio": 1963, "disponible": False},
    {"id": 8, "titulo": "El alquimista", "autor": "Paulo Coelho", "anio": 1988, "disponible": True}
]


# 1. Obtener todos los libros o filtrar por autor
@app.get("/libros")
def obtener_libros(autor: str = None):
    if autor:
        return [
            libro for libro in libros
            if autor.lower() in libro["autor"].lower()
        ]

    return libros


# 2. Obtener solamente los libros disponibles
@app.get("/libros/disponibles")
def obtener_disponibles():
    return [
        libro for libro in libros
        if libro["disponible"] == True
    ]


# 3. Obtener un libro por su ID
@app.get("/libros/{id}")
def obtener_libro(id: int):
    for libro in libros:
        if libro["id"] == id:
            return libro

    raise HTTPException(
        status_code=404,
        detail="Libro no encontrado"
    )
