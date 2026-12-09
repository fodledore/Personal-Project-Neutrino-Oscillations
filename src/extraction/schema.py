#Structure for extracted data
from pydantic import BaseModel

class OscillationParameters(BaseModel):
    theta12_deg: float
    theta13_deg: float
    theta23_deg: float
    delta_m21_sq_ev2: float
    delta_m31_sq_ev2: float
    delta_cp_deg: float
    mass_ordering: str
    source: str