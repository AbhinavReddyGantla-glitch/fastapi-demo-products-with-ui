from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from student_model import Base

DATABASE_URL = "postgresql+psycopg2://postgres:Abhinav%402006@localhost:5432/studentdb"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base.metadata.create_all(bind=engine)

try:
    with engine.connect() as conn:
        print("Database Connected Successfully")

except Exception as e:
    print("Database Connection Error:")
    print(e)