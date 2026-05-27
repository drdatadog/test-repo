from typing import Optional

from sqlalchemy.orm import Session
from sqlalchemy import asc, desc

from app.models import Resource as ResourceModel
from app.schemas import ResourceCreate, ResourceUpdate


def get_resource(db: Session, resource_id: int) -> Optional[ResourceModel]:
    return db.query(ResourceModel).filter(ResourceModel.id == resource_id).first()


def get_resources(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    sort_by: str = "created_at",
    sort_order: str = "desc",
) -> list[ResourceModel]:
    query = db.query(ResourceModel)

    if status:
        query = query.filter(ResourceModel.status == status)

    sort_column = getattr(ResourceModel, sort_by, ResourceModel.created_at)
    order_fn = desc if sort_order == "desc" else asc
    query = query.order_by(order_fn(sort_column))

    return query.offset(skip).limit(limit).all()


def create_resource(db: Session, resource: ResourceCreate) -> ResourceModel:
    db_resource = ResourceModel(**resource.model_dump())
    db.add(db_resource)
    db.commit()
    db.refresh(db_resource)
    return db_resource


def update_resource(
    db: Session, db_resource: ResourceModel, resource: ResourceUpdate
) -> ResourceModel:
    for key, value in resource.model_dump(exclude_unset=True).items():
        setattr(db_resource, key, value)
    db.commit()
    db.refresh(db_resource)
    return db_resource


def delete_resource(db: Session, db_resource: ResourceModel) -> None:
    db.delete(db_resource)
    db.commit()
