# from fastapi import FastAPI
# from app.db.base import Base
# from app.db.session import engine
# from app.models import book   # IMPORTANT

# app = FastAPI()



# @app.get("/test")
# def test():
#     return {"message": "DB Connected"}

# Base.metadata.create_all(bind=engine)


from fastapi import FastAPI
from app.db.base import Base
from app.db.session import engine
from app.models import book
from app.api.v1.book_routes import router as book_router

app = FastAPI()

# create tables
Base.metadata.create_all(bind=engine)

# register routes
app.include_router(book_router)

@app.get("/test")
def test():
    return {"message": "DB Connected"}