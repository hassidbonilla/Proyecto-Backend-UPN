from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app import schemas
from app.controllers import tickets_controller

router = APIRouter(
    prefix="/tickets",
    tags=["tickets"],
)


@router.post("", response_model=schemas.TicketOut, status_code=201)
def create_ticket(body: schemas.TicketCreate, db: Session = Depends(get_db)):
    return tickets_controller.create_ticket(db, body)


@router.get("", response_model=list[schemas.TicketOut])
def list_tickets(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    return tickets_controller.list_tickets(db, skip=skip, limit=limit)


@router.get("/{ticket_id}", response_model=schemas.TicketOut)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    return tickets_controller.get_ticket(db, ticket_id)


@router.put("/{ticket_id}", response_model=schemas.TicketOut)
def update_ticket(ticket_id: int, body: schemas.TicketUpdate, db: Session = Depends(get_db)):
    return tickets_controller.update_ticket(db, ticket_id, body)


@router.delete("/{ticket_id}", status_code=204)
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    return tickets_controller.delete_ticket(db, ticket_id)
