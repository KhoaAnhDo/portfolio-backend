from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session


from database import SessionLocal, engine
from models import Base, Message


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500",
        "http://localhost:5500",
        "https://khoaanhdo.github.io"
        ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# -----------------------------
# Database connection
# -----------------------------

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# -----------------------------
# Contact form data
# -----------------------------

class ContactForm(BaseModel):

    name: str

    email: str

    subject: str

    message: str


# -----------------------------
# Contact API
# -----------------------------

@app.post("/contact")
def receive_contact(
    data: ContactForm,
    db: Session = Depends(get_db)
):

    new_message = Message(
        name=data.name,
        email=data.email,
        subject=data.subject,
        message=data.message
    )

    db.add(new_message)

    db.commit()

    db.refresh(new_message)

    return {
        "success": True,
        "message": "Your message has been received!"
    }