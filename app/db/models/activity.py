from typing import Optional, List

from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship

from app.db.base import Base
from app.db.models.association import organization_activity


class Activity(Base):
    __tablename__ = 'activities'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    parent_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey('activities.id'),
        nullable=True
    )

    parent: Mapped['Activity'] = relationship(
        remote_side=[id],
        back_populates='children',
    )
    children: Mapped[List['Activity']] = relationship(back_populates='parent')
    organizations: Mapped[List['Organization']] = relationship(
        secondary=organization_activity,
        back_populates='activities',
    )
