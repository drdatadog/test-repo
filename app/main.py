from typing import Optional

from fastapi import FastAPI, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app.schemas import Resource, ResourceCreate, ResourceUpdate
from app import crud

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Resource CRUD API", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/resource", response_model=Resource, status_code=status.HTTP_201_CREATED)
def create_resource(resource: ResourceCreate, db: Session = Depends(get_db)):
    return crud.create_resource(db=db, resource=resource)


@app.get("/resource", response_model=list[Resource])
def list_resources(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    status: Optional[str] = Query(None, pattern="^(active|inactive|archived)$"),
    sort_by: str = Query("created_at", pattern="^(id|name|status|created_at|updated_at)$"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$"),
    db: Session = Depends(get_db),
):
    return crud.get_resources(
        db=db, skip=skip, limit=limit, status=status, sort_by=sort_by, sort_order=sort_order
    )


@app.get("/resource/{resource_id}", response_model=Resource)
def read_resource(resource_id: int, db: Session = Depends(get_db)):
    db_resource = crud.get_resource(db=db, resource_id=resource_id)
    if db_resource is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Resource with id {resource_id} not found",
        )
    return db_resource


@app.put("/resource/{resource_id}", response_model=Resource)
def update_resource(
    resource_id: int, resource: ResourceUpdate, db: Session = Depends(get_db)
):
    db_resource = crud.get_resource(db=db, resource_id=resource_id)
    if db_resource is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Resource with id {resource_id} not found",
        )
    return crud.update_resource(db=db, db_resource=db_resource, resource=resource)


@app.delete("/resource/{resource_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_resource(resource_id: int, db: Session = Depends(get_db)):
    db_resource = crud.get_resource(db=db, resource_id=resource_id)
    if db_resource is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Resource with id {resource_id} not found",
        )
    crud.delete_resource(db=db, db_resource=db_resource)
