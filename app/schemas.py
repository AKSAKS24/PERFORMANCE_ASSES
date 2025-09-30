from typing import List, Optional, Any
from pydantic import BaseModel, Field, ConfigDict

# Payload structure
class PayloadItem(BaseModel):
    pgm_name: Optional[str] = None
    inc_name: Optional[str] = None
    type: Optional[str] = None
    name: Optional[str] = None
    class_implementations: Optional[Any] = None
    start_line: Optional[int] = None
    end_line: Optional[int] = None
    code: Optional[str] = None

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "pgm_name": "Z_DEMO",
                    "inc_name": "Z_INC",
                    "type": "PROG",
                    "name": "MAIN",
                    "class_implementations": [],
                    "start_line": 1,
                    "end_line": 999,
                    "code": (
                        "LOOP AT lt_tab INTO ls_tab.\n"
                        "  SELECT * FROM mara INTO TABLE lt_mara WHERE matnr = ls_tab-matnr.\n"
                        "ENDLOOP.\n"
                        "SELECT * FROM mara FOR ALL ENTRIES IN lt_tab WHERE matnr = lt_tab-matnr."
                    )
                }
            ]
        }
    )

# Response structure
class Finding(BaseModel):
    suggestion: str
    snippet: str

class ResponseItem(BaseModel):
    pgm_name: Optional[str] = None
    inc_name: Optional[str] = None
    type: Optional[str] = None
    name: Optional[str] = None
    class_implementations: Optional[Any] = None
    findings: List[Finding] = Field(default_factory=list)