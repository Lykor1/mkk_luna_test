from typing import List

from sqlalchemy import String, Float, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Building(Base):
    __tablename__ = 'buildings'

    id: Mapped[int] = mapped_column(primary_key=True)
    address: Mapped[str] = mapped_column(String(255))

    latitude: Mapped[float] = mapped_column(Float)
    longitude: Mapped[float] = mapped_column(Float)

    organizations: Mapped[List['Organization']] = relationship(
        back_populates='building',
    )

    __table_args__ = (
        Index('ix_building_coordinates', 'latitude', 'longitude'),
    )