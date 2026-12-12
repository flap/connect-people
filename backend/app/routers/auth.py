"""Cadastro, login e identidade do usuário (RF-001)."""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.deps import get_current_user
from app.security import create_access_token, hash_password, verify_password

router = APIRouter(prefix="/auth", tags=["auth"])


def _create_profile(db: Session, user: models.User) -> None:
    if user.role == "candidato":
        db.add(models.CandidateProfile(user=user))
    elif user.role == "tutor":
        db.add(models.TutorProfile(user=user))
    elif user.role == "empresa":
        db.add(models.Company(user=user))


def _token_response(user: models.User) -> schemas.TokenOut:
    return schemas.TokenOut(
        access_token=create_access_token(user.id, user.role),
        user=schemas.UserOut.model_validate(user),
    )


@router.post(
    "/register", response_model=schemas.TokenOut, status_code=status.HTTP_201_CREATED
)
def register(payload: schemas.RegisterIn, db: Session = Depends(get_db)):
    email = payload.email.lower()
    existing = db.query(models.User).filter(models.User.email == email).first()
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="E-mail já cadastrado"
        )
    user = models.User(
        email=email,
        password_hash=hash_password(payload.password),
        role=payload.role,
    )
    db.add(user)
    db.flush()
    _create_profile(db, user)
    db.commit()
    db.refresh(user)
    return _token_response(user)


@router.post("/login", response_model=schemas.TokenOut)
def login(
    form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)
):
    user = (
        db.query(models.User)
        .filter(models.User.email == form.username.lower())
        .first()
    )
    if user is None or not verify_password(form.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos",
        )
    return _token_response(user)


@router.post("/logout")
def logout():
    # JWT é stateless: o cliente descarta o token.
    return {"detail": "Sessão encerrada"}


@router.get("/me", response_model=schemas.UserOut)
def me(user: models.User = Depends(get_current_user)):
    return user