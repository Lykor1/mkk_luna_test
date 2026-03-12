from sqlalchemy import Table, Column, ForeignKey

from app.db.base import Base

organization_activity = Table(
    'organization_activity',
    Base.metadata,
    Column('organization_id', ForeignKey('organizations.id'), primary_key=True),
    Column('activity_id', ForeignKey('activities.id'), primary_key=True),
)
