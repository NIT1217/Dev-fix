from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    #sql-lite allows only one thread so we need it -
    # but when we deal with the MYSQL and postgres - we dont need it
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)






class Base(DeclarativeBase):
    pass


def get_db():
    with SessionLocal() as db:
        yield db