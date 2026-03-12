from sqlalchemy import Table, Column, ForeignKey, Index

from app.db.base import Base

organization_activity = Table(
    'organization_activity',
    Base.metadata,
    Column('organization_id', ForeignKey('organizations.id'), primary_key=True),
    Column('activity_id', ForeignKey('activities.id'), primary_key=True),
)

Index ('ix_org_activity_org', organization_activity.c.organization_id)
Index('ix_org_activity_activity', organization_activity.c.activity_id)
