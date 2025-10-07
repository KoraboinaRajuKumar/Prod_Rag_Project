from pydantic import BaseModel, RootModel
from typing import List, Union


class Metadata(BaseModel):
    # Primary document identification
    Title: str
    Author: List[str]
    
    # Content description
    Summary: List[str]
    Language: str
    SentimentTone: str
    
    # Publication information
    Publisher: str
    DateCreated: str
    LastModifiedDate: str
    
    # Technical metadata
    PageCount: Union[int, str]  # Can be "Not Available"