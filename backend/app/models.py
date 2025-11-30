from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class Component(BaseModel):
    id: str
    name: str
    description: str
    version: str
    download_url: str
    checksum: str
    size: int
    is_required: bool = False
    release_notes: Optional[str] = None

class ComponentsResponse(BaseModel):
    components: List[Component]

class Event(BaseModel):
    session_id: str
    event_type: str  # ping, install, update, error
    component_id: Optional[str] = None
    component_version: Optional[str] = None
    os: str
    arch: str
    installer_version: str
    timestamp: datetime
    error_code: Optional[str] = None
    error_message: Optional[str] = None

class EventResponse(BaseModel):
    status: str = "success"