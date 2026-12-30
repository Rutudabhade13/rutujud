from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel, EmailStr, Field
from pwdlib import PasswordHash
from secrets import token_urlsafe
from fastapi import Header

app = FastAPI(title="Simple Auth API")


@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}


@app.get("/health")
def health():
    return {"status": "ok"}

password_hash = PasswordHash.recommended()
users = {}


class Signup(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


@app.post("/signup", status_code=201)
def signup(data: Signup):
    email = str(data.email).lower()

    if email in users:
        raise HTTPException(status_code=409, detail="Email already registered")

    users[email] = {
        "name": data.name,
        "email": email,
        "password_hash": password_hash.hash(data.password),
    }

    return {"message": "Signup successful", "email": email}


sessions = {}


class Login(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


@app.post("/login")
def login(data: Login):
    email = str(data.email).lower()
    user = users.get(email)

    if user is None or not password_hash.verify(
        data.password, user["password_hash"]
    ):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token = token_urlsafe(32)
    sessions[token] = email

    return {"message": "Login successful", "session_token": token}


@app.get("/me")
def profile(session_token: str = Header(default="")):
    email = sessions.get(session_token)

    if email is None:
        raise HTTPException(status_code=401, detail="Login required")

    user = users[email]
    return {"name": user["name"], "email": user["email"]}