from sqlalchemy.orm import Session
from database import models

def get_stats(db: Session):
    red_count = db.query(models.CalculationRecord).filter(models.CalculationRecord.red == True).count()
    green_count = db.query(models.CalculationRecord).filter(models.CalculationRecord.green == True).count()
    blue_count = db.query(models.CalculationRecord).filter(models.CalculationRecord.blue == True).count()
    return red_count, green_count, blue_count

def guess(db: Session, num: int):

    record = db.query(models.CalculationRecord).filter(models.CalculationRecord.number == num).first()
    if record:
        if record.red: return "red"
        if record.green: return "green"
        if record.blue: return "blue"

    r, g, b = get_stats(db)
    if b <= g * 1.5:
        return "blue"
    elif g <= r:
        return "green"
    return "red"

def reset_database(db: Session):
    db.query(models.CalculationRecord).delete()
    db.commit()

def save_feedback(db: Session, colour: str, num: int):
    record = db.query(models.CalculationRecord).filter(models.CalculationRecord.number == num).first()

    if not record:
        record = models.CalculationRecord(number=num)
        db.add(record)
    
    record.red = (colour == "red")
    record.green = (colour == "green")
    record.blue = (colour == "blue")

    db.commit()