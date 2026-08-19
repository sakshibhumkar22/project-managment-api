from pydantic import BaseModel, field_validator

class CheckName(BaseModel):

    @field_validator("name", mode="before", check_fields=False)
    @classmethod
    def name_fromate(cls, value):
        if not value:
            raise ValueError("Value can not be none")
        value=" ".join(value.strip().split())

        if len(value) < 2:
            raise ValueError("Name should be more than 2 letters")
        return value.title()

    
    
    
