from fastapi import APIRouter
from models.note import Note
from config.db import conn
from schema.note import note_entity, notes_entity

note = APIRouter()

@note.get("/")

