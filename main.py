from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
import app.solver as solver 
from database import models
from database.database import engine, get_db

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

class EquationResponse(BaseModel):
    colour: str

@app.get("/guess", response_model=EquationResponse)
def guess_api(num: int, db: Session = Depends(get_db)):
    res = solver.guess(db, num)
    return {"colour": res}

@app.get("/feedback")
def get_feedback_api(colour: str, num: int, db: Session = Depends(get_db)):
    if colour not in ["red", "green", "blue"]:
        raise HTTPException(status_code=400, detail="Invalid colour")
    solver.save_feedback(db, colour, num)
    return {"status": "ok"}

@app.get("/new_game")
def new_game_api(db: Session = Depends(get_db)):
    solver.reset_database(db)
    return {"message": "cleared"}