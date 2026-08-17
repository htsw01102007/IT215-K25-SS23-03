from typing import List
from fastapi import HTTPException, status
from database import RESOURCES
from schemas.resource_schema import ResourceCreate


class ResourceService:
    @staticmethod
    def get_resources(current_user: dict) -> List[dict]:

        if current_user["role"] == "admin":
            return RESOURCES
        return [r for r in RESOURCES if r["is_published"]]

    @staticmethod
    def get_resource_detail(resource_id: int, current_user: dict) -> dict:
        res = next((r for r in RESOURCES if r["id"] == resource_id), None)

        if not res:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resource not found")


        if current_user["role"] != "admin" and not res["is_published"]:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resource not found")

        return res

    @staticmethod
    def create_resource(req: ResourceCreate, admin_user: dict) -> dict:
        new_id = max([r["id"] for r in RESOURCES], default=0) + 1
        new_resource = {
            "id": new_id,
            "title": req.title,
            "description": req.description,
            "url": req.url,
            "is_published": req.is_published,
            "created_by": admin_user["username"],
        }
        RESOURCES.append(new_resource)
        return new_resource

    @staticmethod
    def publish_resource(resource_id: int, is_published: bool) -> dict:
        res = next((r for r in RESOURCES if r["id"] == resource_id), None)

        if not res:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resource not found")

        res["is_published"] = is_published
        return res

    @staticmethod
    def delete_resource(resource_id: int) -> dict:
        global RESOURCES
        res = next((r for r in RESOURCES if r["id"] == resource_id), None)

        if not res:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resource not found")

        RESOURCES = [r for r in RESOURCES if r["id"] != resource_id]
        return {"message": "Resource deleted successfully"}