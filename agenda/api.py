from datetime import datetime
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel


class Health(BaseModel):
    status: Literal['ok'] = 'ok'


class AgendaItem(BaseModel):
    id: str
    title: str
    kind: Literal['attendance', 'deadline', 'waiting']
    status: Literal['open', 'needs_review', 'done', 'cancelled']
    when: datetime | None = None
    location: str | None = None
    revision: int


class AgendaPage(BaseModel):
    items: list[AgendaItem]


app = FastAPI(title='Personal Agenda', version='0.1.0')


@app.get('/healthz')
def health() -> Health:
    return Health()


@app.get('/api/v1/agenda')
def list_agenda() -> AgendaPage:
    return AgendaPage(items=[])
