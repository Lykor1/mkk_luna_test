
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import mapped_column, Mapped, relationship

from app.db.base import Base


class Phone(Base):
    __tablename__ = 'phones'

    id: Mapped[int] = mapped_column(primary_key=True)
    phone_number: Mapped[str] = mapped_column(String(20))
    organization_id: Mapped[int] = mapped_column(ForeignKey('organizations.id'))

    organization: Mapped['Organization'] = relationship(back_populates='phones')
