Product API with FastAPI

A FastAPI service to manage products with images, tags, and tax calculations, demonstrating complex Pydantic validations.

Features

Create products with name, price, optional description, and taxes

Attach multiple images and tags to products

Validate image URLs and product name length (max 100 characters)

Calculate price including taxes automatically

Simple and extendable FastAPI setup

Tech Stack

Python 3.10+

FastAPI

Pydantic

Typing (List, Optional)

Installation

Clone the repository:

git clone https://github.com/darkblade1995/product-api-fastapi.git
cd product-api-fastapi


Create virtual environment:

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate


Install dependencies:

pip install fastapi pydantic uvicorn

Run the API
uvicorn main:app --reload


Open in browser:

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

API Endpoints
Root

GET / – API status and welcome message

Products

POST /productos/ – Create a product with tags and images, returns price with taxes

Example request body:

{
  "nombre": "Camiseta",
  "precio": 50.0,
  "descripcion": "Camiseta de algodón",
  "impuestos": 0.19,
  "tags": [{"id": 1, "nombre": "Ropa"}],
  "imagenes": [{"url": "https://example.com/camiseta.png", "nombre": "Camiseta frontal"}]
}


Example response:

{
  "mensaje": "Producto recibido correctamente",
  "producto": {...},
  "precio_con_impuestos": 59.5
}

Why this project matters

Demonstrates Pydantic data validation with nested models

Shows how to manage complex data structures (tags, images)

Provides a foundation for e-commerce or inventory APIs

Author

Luis Fernando Agamez – Software Engineer

🔗 LinkedIn: https://www.linkedin.com/in/luis-fernando-agamez-44383b267/

🌐 Portfolio: https://darkblade1995.github.io/mi-portafolio/

📺 YouTube: https://www.youtube.com/@ProgramandoconLucho