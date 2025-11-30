import fastapi 
from  livraria.model import *  
from livraria.schema import *
from fastapi import Depends, FastAPI, HTTPException
from http import HTTPStatus
from livraria.security import *
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from livraria.database import get_session

app = FastAPI()

@app.get('/')
def read_root():
    return {'message': 'Olá Mundo!'}


@app.get('/mostra_livro', response_model=list[LivroPublic])
def read_books(session: Session = Depends(get_session)):
    livros = session.query(Livro).all()
    return livros
 

@app.post('/add_livros/', response_model=LivroPublic)
def create_books(livro: LivroSchema, session: Session = Depends(get_session)):

    db_user = Livro(
        nome=livro.nome,
        genero=livro.genero
    )

    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return db_user


@app.delete('/delete_livro')
def delete_livro():
    return {'message': 'deleta add_livro'}




@app.post('/users/', status_code=HTTPStatus.CREATED, response_model=UserPublic)
def create_user(user: UserSchema, session: Session = Depends(get_session)):

    db_user = session.scalar(
        select(User).where(
            (User.username == user.username) | (User.email == user.email)


        )
    )

    if db_user:
        if db_user.username == user.username:


            raise HTTPException(
                status_code=HTTPStatus.CONFLICT,
                detail='Username already exists',
            )
        elif db_user.email == user.email:
            raise HTTPException(
                status_code=HTTPStatus.CONFLICT,
                detail='Email already exists',
            )

    db_user = User(
        username=user.username,  password=get_password_hash(user.password), email=user.email
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return db_user


@app.get('/users/', response_model=UserList)
def read_users(
    skip: int = 0, limit: int = 100, session: Session = Depends(get_session)
):
    users = session.scalars(select(User).offset(skip).limit(limit)).all()
    return {'users': users}


@app.post('/token',response_model=Token)
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session),
):
    user = session.scalar(select(User).where(User.email == form_data.username))

    if not user:
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail='Incorrect email or password'
        )

    if not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail='Incorrect email or password'
        )

    access_token = create_access_token(data={'sub': user.email})

    return {'access_token': access_token, 'token_type': 'Bearer'}































































