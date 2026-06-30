from flask import Flask, request, jsonify


app = Flask(__name__)

#Repositorio temporal de datos
#Esto no representa persistencia de datos 
libros = {
    101 : {
        "id": 101, "Titulo": "Clean Code", "Autor": "Robert C.", "Disponible":True,
    },
   102: {
  "id": 102,
  "Titulo": "Python Crash Course",
  "Autor": "Eric Matthes",
  "Disponible": True
},
   103: {
  "id": 103,
  "Titulo": "Architecture Patterns with Python",
  "Autor": "Harry Percival",
  "Disponible":False
}
}

@app.get("/")
def inicio():
    return jsonify(
        {
            "mensaje": " API REST de Biblioteca Universitaria",
            "version":"1.0",
            "endpoints": [
                "GET /libros", #Muestra todos los libros
                "GET /libros/<id>",#Informacion de un libro
                "POST /libros", #Crear un nuevo libro
                "PUT /libros/<id>" #Modificar la disponibilidad
                "DELETE /libros/<id>"#borrar un libro
            ]
        }
    )

if __name__ == "__main__":
    app.run(debug=True)