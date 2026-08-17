from typing import List
from fastapi import APIRouter, Depends, status
from schemas.resource_schema import ResourceCreate, ResourceResponse
from services.resource_service import ResourceService
from dependencies.auth_dep import get_current_user, require_admin

router = APIRouter(prefix="/resources", tags=["Resources"])


@router.get("", response_model=List[ResourceResponse])
def get_resources(current_user: dict = Depends(get_current_user)):
    return ResourceService.get_resources(current_user)


@router.get("/{resource_id}", response_model=ResourceResponse)
def get_resource_detail(resource_id: int, current_user: dict = Depends(get_current_user)):
    return ResourceService.get_resource_detail(resource_id, current_user)


@router.post("", response_model=ResourceResponse, status_code=status.HTTP_201_CREATED)
def create_resource(req: ResourceCreate, admin_user: dict = Depends(require_admin)):
    return ResourceService.create_resource(req, admin_user)


@router.patch("/{resource_id}/publish", response_model=ResourceResponse)
def publish_resource(resource_id: int, is_published: bool, admin_user: dict = Depends(require_admin)):
    return ResourceService.publish_resource(resource_id, is_published)


@router.delete("/{resource_id}")
def delete_resource(resource_id: int, admin_user: dict = Depends(require_admin)):
    return ResourceService.delete_resource(resource_id)