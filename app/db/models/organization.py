from typing import List

from sqlalchemy import String, ForeignKey, Index
from sqlalchemy.orm import mapped_column, Mapped, relationship

from app.db.base import Base
from app.db.models.association import organization_activity


class Organization(Base):
    __tablename__ = 'organizations'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    building_id: Mapped[int] = mapped_column(ForeignKey('buildings.id'))

    building: Mapped['Building'] = relationship(back_populates='organizations')
    phones: Mapped[List['Phone']] = relationship(
        back_populates='organization',
        cascade='all, delete-orphan',
    )
    activities: Mapped[List['Activity']] = relationship(
        secondary=organization_activity,
        back_populates='organizations',
    )

    __table_args__ = (
        Index('ix_org_name', 'name'),
    )
