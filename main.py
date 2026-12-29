
import sqlite3
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="API de Biblioteca")

# CONEXIÓN A SQLITE
def conectar():
    conexion = sqlite3.connect("biblioteca.db")
    conexion.row_factory = sqlite3.Row
    return conexion


# CREAR TABLA
def crear_tabla():
    conexion = conectar()

    conexion.execute("""
        CREATE TABLE IF NOT EXISTS libros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            anio INTEGER NOT NULL,
            disponible BOOLEAN NOT NULL
        )
    """)

    # Registrar libros iniciales solamente si la tabla está vacía
    cantidad = conexion.execute(
        "SELECT COUNT(*) FROM libros"
    ).fetchone()[0]

    if cantidad == 0:
        libros_iniciales = [
            ("Cien años de soledad", "Gabriel García Márquez", 1967, True),
            ("Don Quijote de la Mancha", "Miguel de Cervantes", 1605, False),
            ("El principito", "Antoine de Saint-Exupéry", 1943, True),
            ("1984", "George Orwell", 1949, True),
            ("Orgullo y prejuicio", "Jane Austen", 1813, True),
            ("Rayuela", "Julio Cortázar", 1963, False),
            ("El alquimista", "Paulo Coelho", 1988, True)
        ]

        conexion.executemany("""
            INSERT INTO libros (titulo, autor, anio, disponible)
            VALUES (?, ?, ?, ?)
        """, libros_iniciales)

    conexion.commit()
    conexion.close()


crear_tabla()


# MODELO PYDANTIC
class Libro(BaseModel):
    titulo: str = Field(min_length=1)
    autor: str = Field(min_length=1)
    anio: int = Field(gt=1400)
    disponible: bool = True

    @field_validator("titulo", "autor")
    @classmethod
    def validar_texto(cls, valor):
        valor = valor.strip()

        if not valor:
            raise ValueError("El campo no puede estar vacío")

        return valor


# 1. REGISTRAR UN LIBRO
@app.post("/libros", status_code=status.HTTP_201_CREATED)
def crear_libro(libro: Libro):
    conexion = conectar()

    cursor = conexion.execute("""
        INSERT INTO libros (titulo, autor, anio, disponible)
        VALUES (?, ?, ?, ?)
    """, (libro.titulo, libro.autor, libro.anio, libro.disponible))

    nuevo_id = cursor.lastrowid
    conexion.commit()

    resultado = conexion.execute(
        "SELECT * FROM libros WHERE id = ?", (nuevo_id,)
    ).fetchone()

    conexion.close()
    return dict(resultado)


# 2. OBTENER TODOS LOS LIBROS
@app.get("/libros")
def obtener_libros(autor: str = None):
    conexion = conectar()

    if autor:
        libros = conexion.execute(
            "SELECT * FROM libros WHERE autor LIKE ?",
            (f"%{autor}%",)
        ).fetchall()
    else:
        libros = conexion.execute(
            "SELECT * FROM libros"
        ).fetchall()

    conexion.close()
    return [dict(libro) for libro in libros]


# 3. OBTENER LIBRO POR ID
@app.get("/libros/{id}")
def obtener_libro(id: int):
    conexion = conectar()

    libro = conexion.execute(
        "SELECT * FROM libros WHERE id = ?", (id,)
    ).fetchone()

    conexion.close()

    if libro is None:
        raise HTTPException(status_code=404, detail="Libro no encontrado")

    return dict(libro)


# 4. ACTUALIZAR LIBRO
@app.put("/libros/{id}")
def actualizar_libro(id: int, libro: Libro):
    conexion = conectar()

    cursor = conexion.execute("""
        UPDATE libros
        SET titulo = ?, autor = ?, anio = ?, disponible = ?
        WHERE id = ?
    """, (libro.titulo, libro.autor, libro.anio, libro.disponible, id))

    conexion.commit()

    if cursor.rowcount == 0:
        conexion.close()
        raise HTTPException(status_code=404, detail="Libro no encontrado")

    resultado = conexion.execute(
        "SELECT * FROM libros WHERE id = ?", (id,)
    ).fetchone()

    conexion.close()
    return dict(resultado)


# 5. ELIMINAR LIBRO
@app.delete("/libros/{id}")
def eliminar_libro(id: int):
    conexion = conectar()

    cursor = conexion.execute(
        "DELETE FROM libros WHERE id = ?", (id,)
    )

    conexion.commit()
    conexion.close()

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Libro no encontrado")

    return {"mensaje": "Libro eliminado correctamente"}
