
from pathlib import Path
from jinja2 import Template


class PromptManager:

    def __init__(self, prompt_directory="prompts"):
        self.prompt_directory = Path(prompt_directory)

    def load_template(self, template_name: str) -> Template:
        template_path = self.prompt_directory / template_name

        if not template_path.exists():
            raise FileNotFoundError(
                f"Prompt template not found: {template_path}"
            )

        prompt_text = template_path.read_text(
            encoding="utf-8"
        )

        return Template(prompt_text)

    def render(self, template_name: str, **kwargs) -> str:
        template = self.load_template(template_name)
        return template.render(**kwargs)
