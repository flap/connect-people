"""Dependências de autenticação e autorização."""

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app import models
from app.database import get_db
from app.security import decode_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
) -> models.User:
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciais inválidas ou expiradas",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = decode_token(token)
        user_id = int(payload["sub"])
    except Exception:
        raise credentials_error
    user = db.get(models.User, user_id)
    if user is None:
        raise credentials_error
    return user


def require_roles(*roles: str):
    def dependency(user: models.User = Depends(get_current_user)) -> models.User:
        if user.role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Acesso não permitido para este perfil",
            )
        return user

    return dependency


def get_candidate_profile(
    user: models.User = Depends(require_roles("candidato")),
) -> models.CandidateProfile:
    return user.candidate_profile


def get_tutor_profile(
    user: models.User = Depends(require_roles("tutor")),
) -> models.TutorProfile:
    return user.tutor_profile


def get_company(
    user: models.User = Depends(require_roles("empresa")),
) -> models.Company:
    return user.company


def require_complete_tutor(
    tutor: models.TutorProfile = Depends(get_tutor_profile),
) -> models.TutorProfile:
    if not tutor.is_complete:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Complete o cadastro de tutor (nome, área e bio) para continuar",
        )
    return tutor


def require_complete_company(
    company: models.Company = Depends(get_company),
) -> models.Company:
    if not company.is_complete:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Complete o cadastro da empresa (nome, segmento e descrição) para continuar",
        )
    return company


def require_complete_candidate(
    candidate: models.CandidateProfile = Depends(get_candidate_profile),
) -> models.CandidateProfile:
    if not candidate.is_complete:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Complete seu perfil profissional para continuar",
        )
    return candidate