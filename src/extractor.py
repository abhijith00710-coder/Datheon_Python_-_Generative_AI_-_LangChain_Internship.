
from src.schemas import ResumeData, InvoiceData
from src.prompt_manager import PromptManager
from src.llm_client import GroqClient


class DocumentExtractor:

    def __init__(self, model="openai/gpt-oss-120b"):
        self.prompt_manager = PromptManager()
        self.llm = GroqClient()

    def extract_resume(self, text: str) -> ResumeData:
        prompt = self.prompt_manager.render(
            "resume_prompt.txt",
            document_text=text
        )

        return self.llm.extract(
            prompt=prompt,
            schema=ResumeData
        )

    def extract_invoice(self, text: str) -> InvoiceData:
        prompt = self.prompt_manager.render(
            "invoice_prompt.txt",
            document_text=text
        )

        return self.llm.extract(
            prompt=prompt,
            schema=InvoiceData
        )
