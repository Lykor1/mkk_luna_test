from sqlalchemy import ForeignKey, String, UniqueConstraint, Index
from sqlalchemy.orm import mapped_column, Mapped, relationship

from app.db.base import Base


class Phone(Base):
    __tablename__ = 'phones'

    id: Mapped[int] = mapped_column(primary_key=True)
    phone_number: Mapped[str] = mapped_column(String(20), nullable=False)
    organization_id: Mapped[int] = mapped_column(
        ForeignKey('organizations.id'),
        index=True
    )

    organization: Mapped['Organization'] = relationship(back_populates='phones')

    __table_args__ = (
        UniqueConstraint('phone_number', name='uq_phone_number'),
        Index('ix_phone_org', 'organization_id')
    )
