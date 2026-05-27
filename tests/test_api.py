import pytest
from fastapi import status

from app.schemas import ResourceCreate, ResourceUpdate
from app import crud


class TestCreateResource:
    def test_create_resource(self, client):
        payload = {"name": "Test Resource", "description": "A test resource", "status": "active"}
        response = client.post("/resource", json=payload)
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name"] == "Test Resource"
        assert data["description"] == "A test resource"
        assert data["status"] == "active"
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data

    def test_create_resource_minimal(self, client):
        payload = {"name": "Minimal"}
        response = client.post("/resource", json=payload)
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name"] == "Minimal"
        assert data["description"] is None
        assert data["status"] == "active"

    def test_create_resource_empty_name(self, client):
        response = client.post("/resource", json={"name": ""})
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_resource_invalid_status(self, client):
        response = client.post("/resource", json={"name": "Bad", "status": "invalid"})
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestListResources:
    def test_list_resources_empty(self, client):
        response = client.get("/resource")
        assert response.status_code == status.HTTP_200_OK
        assert response.json() == []

    def test_list_resources(self, client, db_session):
        crud.create_resource(db_session, ResourceCreate(name="A"))
        crud.create_resource(db_session, ResourceCreate(name="B"))
        response = client.get("/resource")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data) == 2

    def test_list_resources_with_status_filter(self, client, db_session):
        crud.create_resource(db_session, ResourceCreate(name="Active", status="active"))
        crud.create_resource(db_session, ResourceCreate(name="Inactive", status="inactive"))
        response = client.get("/resource", params={"status": "active"})
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data) == 1
        assert data[0]["name"] == "Active"

    def test_list_resources_pagination(self, client, db_session):
        for i in range(5):
            crud.create_resource(db_session, ResourceCreate(name=f"Resource {i}"))
        response = client.get("/resource", params={"skip": 1, "limit": 2})
        data = response.json()
        assert len(data) == 2

    def test_list_resources_invalid_status_filter(self, client):
        response = client.get("/resource", params={"status": "unknown"})
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestReadResource:
    def test_read_resource(self, client, db_session):
        db_resource = crud.create_resource(
            db_session, ResourceCreate(name="Readable", description="Can read me")
        )
        response = client.get(f"/resource/{db_resource.id}")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["name"] == "Readable"
        assert data["description"] == "Can read me"

    def test_read_resource_not_found(self, client):
        response = client.get("/resource/9999")
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert "not found" in response.json()["detail"]

    def test_read_resource_invalid_id(self, client):
        response = client.get("/resource/abc")
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestUpdateResource:
    def test_update_resource(self, client, db_session):
        db_resource = crud.create_resource(
            db_session, ResourceCreate(name="Old", description="Old desc")
        )
        response = client.put(
            f"/resource/{db_resource.id}",
            json={"name": "New", "description": "New desc"},
        )
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["name"] == "New"
        assert data["description"] == "New desc"

    def test_partial_update_resource(self, client, db_session):
        db_resource = crud.create_resource(
            db_session, ResourceCreate(name="Original", description="Original desc")
        )
        response = client.put(
            f"/resource/{db_resource.id}",
            json={"name": "Updated Name"},
        )
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["name"] == "Updated Name"
        assert data["description"] == "Original desc"

    def test_update_resource_not_found(self, client):
        response = client.put("/resource/9999", json={"name": "Nope"})
        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_update_resource_invalid_status(self, client, db_session):
        db_resource = crud.create_resource(
            db_session, ResourceCreate(name="Test")
        )
        response = client.put(
            f"/resource/{db_resource.id}",
            json={"status": "bogus"},
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestDeleteResource:
    def test_delete_resource(self, client, db_session):
        db_resource = crud.create_resource(
            db_session, ResourceCreate(name="ToDelete")
        )
        response = client.delete(f"/resource/{db_resource.id}")
        assert response.status_code == status.HTTP_204_NO_CONTENT

        get_response = client.get(f"/resource/{db_resource.id}")
        assert get_response.status_code == status.HTTP_404_NOT_FOUND

    def test_delete_resource_not_found(self, client):
        response = client.delete("/resource/9999")
        assert response.status_code == status.HTTP_404_NOT_FOUND


class TestCrudFunctions:
    def test_get_resources_with_sorting(self, db_session):
        crud.create_resource(db_session, ResourceCreate(name="B"))
        crud.create_resource(db_session, ResourceCreate(name="A"))
        resources = crud.get_resources(db_session, sort_by="name", sort_order="asc")
        assert resources[0].name == "A"
        assert resources[1].name == "B"

    def test_get_resource_nonexistent(self, db_session):
        result = crud.get_resource(db_session, 9999)
        assert result is None

    def test_delete_resource_removes_it(self, db_session):
        resource = crud.create_resource(db_session, ResourceCreate(name="Temp"))
        resource_id = resource.id
        crud.delete_resource(db_session, resource)
        assert crud.get_resource(db_session, resource_id) is None
