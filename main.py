from fastapi import FastAPI

from student import Student
from product import Product

from student_model import StudentDB
from product_model import ProductDB

from database import SessionLocal

app = FastAPI()


# STUDENT APIS


@app.post("/students")
def add_student(student: Student):

    db = SessionLocal()

    db_student = StudentDB(
        id=student.id,
        name=student.name,
        email=student.email,
        branch=student.branch
    )

    db.add(db_student)
    db.commit()

    return student


@app.get("/students")
def get_students():

    db = SessionLocal()

    return db.query(StudentDB).all()


@app.get("/students/{id}")
def get_student(id: int):

    db = SessionLocal()

    student = db.query(StudentDB)\
                .filter(StudentDB.id == id)\
                .first()

    if student:
        return student

    return {"message": "Student not found"}


# PRODUCT APIS

@app.post("/products")
def add_product(product: Product):

    db = SessionLocal()

    db_product = ProductDB(
        id=product.id,
        name=product.name,
        price=product.price,
        quantity=product.quantity
    )

    db.add(db_product)
    db.commit()

    return product


@app.get("/products")
def get_products():

    db = SessionLocal()

    return db.query(ProductDB).all()


@app.put("/products/{id}")
def update_product(id: int, updated_product: Product):

    db = SessionLocal()

    product = db.query(ProductDB)\
                .filter(ProductDB.id == id)\
                .first()

    if not product:
        return {"message": "Product not found"}

    product.name = updated_product.name
    product.price = updated_product.price
    product.quantity = updated_product.quantity

    db.commit()

    return product


@app.delete("/products/{id}")
def delete_product(id: int):

    db = SessionLocal()

    product = db.query(ProductDB)\
                .filter(ProductDB.id == id)\
                .first()

    if product:
        db.delete(product)
        db.commit()

        return {"message": "Product deleted"}

    return {"message": "Product not found"}