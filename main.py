from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from fastapi.security import OAuth2PasswordRequestForm

# Importamos nuestros archivos locales
import models, auth, database

app = FastAPI(title="Examen Trimestral - Gestión de Incidentes")

# Crear las tablas en MySQL al arrancar
models.Base.metadata.create_all(bind=database.engine)

# --- ENDPOINT 1: LOGIN (Público) ---
# Este es el que genera el token JWT
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Verificamos contra el usuario fijo definido en auth.py
    if form_data.username == auth.USER_TEST["username"] and form_data.password == auth.USER_TEST["password"]:
        access_token = auth.create_access_token(data={"sub": form_data.username})
        return {"access_token": access_token, "token_type": "bearer"}
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Usuario o contraseña incorrectos"
    )

# --- ENDPOINT 2: LISTAR INCIDENCIAS (Público) ---
@app.get("/incidencias")
def get_incidencias(db: Session = Depends(database.get_db)):
    return db.query(models.Incidencia).all()

# --- ENDPOINT 3: CREAR INCIDENCIA (PROTEGIDO) ---
# Solo funciona si envías el Token JWT
@app.post("/incidencias", status_code=status.HTTP_201_CREATED)
def create_incidencia(
    titulo: str, 
    descripcion: str, 
    prioridad: str, 
    estado: str, 
    db: Session = Depends(database.get_db),
    current_user: str = Depends(auth.get_current_user) # Esta línea protege el endpoint
):
    nueva_incidencia = models.Incidencia(
        titulo=titulo, 
        descripcion=descripcion, 
        prioridad=prioridad, 
        estado=estado
    )
    db.add(nueva_incidencia)
    db.commit()
    db.refresh(nueva_incidencia)
    return nueva_incidencia

# --- ENDPOINT 4: INFO USUARIO (PROTEGIDO) ---
# Requisito del examen: "obtener información del token"
@app.get("/users/me")
def read_users_me(current_user: str = Depends(auth.get_current_user)):
    return {"mensaje": "Token válido", "usuario_autenticado": current_user}