"""
Common Authentication Schemas
"""

from pydantic import BaseModel



class PaginationRequest(BaseModel):

    page: int = 1

    limit: int = 10



class IDResponse(BaseModel):

    id: int