from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from .core import settings
from .models import ContactMessage
from .schemas import Contact

engine = create_engine(settings.database_url, pool_pre_ping=True, hide_parameters=True)


def save(contact: Contact) -> None:
    with Session(engine) as session, session.begin():
        session.add(ContactMessage(**contact.model_dump(exclude={"website"})))
