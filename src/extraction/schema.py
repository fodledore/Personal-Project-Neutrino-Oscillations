#Structure for extracted data
from pydantic import BaseModel, Field
from typing import Literal

class NeutrinoParameters(BaseModel):
    #To think about: implement degrees more than 0, some literature may give negative degrees instead of in range 0-360, 
    #however standard seems to be 0-360
    #TODO: Add page number where data was extracted
    theta12_deg: float = Field(description="Mixing angle given in degrees, also called solar mixing angle.", ge = 0, le = 360)
    theta13_deg: float = Field(description="Mixing angle given in degrees, also called reactor mixing angle.", ge = 0, le = 360)
    theta23_deg: float = Field(description="Mixing angle given in degrees, also called atmospheric mixing angle.", ge = 0, le = 360)
    delta_m21_sq_ev2: float = Field(description="Mass-squared difference m2^2 - m1^2 given in eV^2", ge=0)
    delta_m31_sq_ev2: float = Field(description="Mass-squared difference m3^2 - m1^2 given in eV^2", ge=0)
    delta_cp_deg: float = Field(description="delta_CP phase given in degrees", ge = 0, le = 360)
    mass_ordering: Literal["normal", "Normal", "inverted", "Inverted"] = Field(description="Mass-ordering.")
    source:str = Field(description="File path for the extracted pdf")

class MixingAngles(BaseModel):
    #Only use the mixing angles, for testing
    theta12_deg: float = Field(description="Mixing angle given in degrees, also called solar mixing angle.")
    theta13_deg: float = Field(description="Mixing angle given in degrees, also called reactor mixing angle.")
    theta23_deg: float = Field(description="Mixing angle given in degrees, also called atmospheric mixing angle.")