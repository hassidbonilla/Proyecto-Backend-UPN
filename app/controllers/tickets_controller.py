from sqlalchemy.orm import Session
from fastapi import HTTPException

from app import schemas, crud, models


def create_ticket(db: Session, body: schemas.TicketCreate):
    # Validar usuario que genera el ticket
    usuario = db.get(models.Usuario, body.usuario_id)
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuario no existe")

    # Validar técnico (si viene)
    if body.tecnico_id is not None:
        tecnico = db.get(models.Tecnico, body.tecnico_id)
        if not tecnico:
            raise HTTPException(status_code=400, detail="Técnico no existe")

    return crud.create_ticket(db, body)


def list_tickets(db: Session, skip: int, limit: int):
    return crud.list_tickets(db, skip=skip, limit=limit)


def get_ticket(db: Session, ticket_id: int):
    ticket = crud.get_ticket(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket no encontrado")
    return ticket


def update_ticket(db: Session, ticket_id: int, body: schemas.TicketUpdate):
    ticket = get_ticket(db, ticket_id)
    ticket = crud.update_ticket(db, ticket, body)
    return ticket


def delete_ticket(db: Session, ticket_id: int):
    ticket = get_ticket(db, ticket_id)
    crud.delete_ticket(db, ticket)
    return None
