from enum import Enum  # for status and priorities values, status like open, inprogress, closed.
from pydantic import BaseModel, Field # basemodel to create schemas to inherits the classes, field for tagging the fields like minlength or maxlength etc.
from typing import Optional # we are going to have optional fields specifically for update status

class IssueStatus( str, Enum ):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"

class IssuePriorities( str, Enum ):
    low = "low"
    medium = "medium"
    high = "high"

class IssueCreate( BaseModel ):
    title: str = Field( min_length=3, max_length=100)
    description: str = Field(min_length=5, max_length=1000)
    priority: IssuePriorities = IssuePriorities.medium

class IssueUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_length=100)
    description: Optional[str] = Field(
        default=None, min_length=5, max_length=2000)
    priority: Optional[IssuePriorities] = None
    status: Optional[IssueStatus] = None

# fetcing the issues
class IssueOut(BaseModel):
    id: str
    title: str
    description: str
    priority: IssuePriorities
    status: IssueStatus
