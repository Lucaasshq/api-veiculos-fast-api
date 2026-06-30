# from sqlalchemy import create_engine
# import sqlalchemy
# from sqlalchemy.orm import sessionmaker, declarative_base


# # Database setup
# DATABASE_URL = "sqlite:///./test.db"
# engine = create_engine(DATABASE_URL)
# SessionaLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Base = declarative_base()

# def get_db():
#     db = SessionaLocal()
#     try:
#         yield db
#     finally:
#         db.close()