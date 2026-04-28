from pydantic import BaseModel, Field
from typing import List, Optional

class SafetyFlag(BaseModel):
    hazard_type: str = Field(description="The type of safety hazard detected (e.g., 'Choking Hazard', 'Skin Irritation', 'Structural Failure').")
    description: str = Field(description="A brief description of the issue based strictly on the reviews.")
    severity: str = Field(description="Must be 'Low', 'Medium', or 'High'.")
    source_quotes: List[str] = Field(description="Exact quotes from the reviews that support this safety flag. Must not be invented.")

class MomsVerdict(BaseModel):
    is_sufficient_data: bool = Field(description="True if the reviews provide enough specific detail to form a verdict. False if reviews are too generic (e.g., just saying 'good' or 'nice') or completely off-topic.")
    overall_sentiment_score: Optional[int] = Field(description="Score out of 10. Null if is_sufficient_data is False.")
    verdict_en: Optional[str] = Field(description="A 2-3 sentence synthesized verdict for a mother looking to buy this. Null if is_sufficient_data is False.")
    verdict_ar: Optional[str] = Field(description="Native-sounding Arabic translation of the verdict. Must not sound literal/robotic. Null if is_sufficient_data is False.")
    top_pros: Optional[List[str]] = Field(description="Up to 3 pros. Null if is_sufficient_data is False.")
    top_cons: Optional[List[str]] = Field(description="Up to 3 cons. Null if is_sufficient_data is False.")
    safety_flags: List[SafetyFlag] = Field(description="Any safety hazards detected. Empty list if none.")
    escalate_to_qa: bool = Field(description="True if any High severity safety flags are detected, requiring human QA intervention.")
