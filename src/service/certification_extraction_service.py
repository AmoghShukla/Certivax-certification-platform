import logging
from pydantic import BaseModel
# Import BinaryContent wrapper
from pydantic_ai import Agent, BinaryContent 
from fastapi import UploadFile

logger = logging.getLogger(__name__)

class CertificateData(BaseModel):
    passing_year: int

certificate_agent = Agent(
    "google:gemini-2.5-flash",
    output_type=CertificateData,
    system_prompt=(
        "You are given an image of an academic or professional certificate. "
        "Extract only the year of passing or year of completion from it. "
        "Return just the 4-digit year as an integer. "
        "If you cannot find a year, return 0."
    )
)

class CertificateExtractionService:

    @staticmethod
    async def extract_passing_year(file: UploadFile):
        file_bytes = await file.read()
        await file.seek(0)

        media_type = file.content_type or "image/jpeg"

        try:
            result = await certificate_agent.run(
                user_prompt=[
                    "Please extract the passing year from this certificate.",
                    BinaryContent(
                        data=file_bytes,
                        media_type=media_type,
                    )
                ]
            )
            return result.output.passing_year

        except Exception as e:
            logger.error(f"Pydantic AI Agent Execution Failed: {str(e)}", exc_info=True)
            raise e