from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
import json
import os

class UIGenerationChain:
    def __init__(self):
        self.components = self._load_components()
        self.prompt = self._create_prompt_template()
        self.parser = JsonOutputParser()
        
    def _load_components(self):
        try:
            components_path = os.path.join(
                os.path.dirname(__file__), 
                "../../design-system/components.json"
            )
            with open(components_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {"components": []}  # Return empty components if file not found
    
    def _create_prompt_template(self):
        template = """
        You are a world-class UI/UX designer who generates structured UI layouts in JSON format.
        Your task is to create a UI for a loan selection screen based on the user's request and the provided context.
        You MUST strictly adhere to all UX Guidelines and only use the components available in the Component Library.

        **COMPONENT LIBRARY (Your available tools):**
        {components_json}

        **USER REQUEST:**
        "{user_request}"

        Based on the above, generate a valid JSON object representing the UI component tree for the loan selection screen.
        The root component must be "Page". Map the loan data into the slider props correctly (min, max, etc.).

        **OUTPUT JSON:**
        """
        return ChatPromptTemplate.from_template(template)

    async def generate_ui(self, user_request: str, loan_data: dict):
        # For now, return a mock response
        return {
            "name": "Page",
            "props": {
                "children": [
                    {
                        "name": "Heading",
                        "props": {"level": 1, "text": "Choose Your Loan Plan"}
                    },
                    {
                        "name": "Slider",
                        "props": {
                            "id": "amount_slider",
                            "label": "Loan Amount",
                            "min": loan_data["min_amount"],
                            "max": loan_data["max_amount"],
                            "step": loan_data["step_amount"],
                            "defaultValue": loan_data["default_amount"],
                            "unit": "$"
                        }
                    },
                    {
                        "name": "Button",
                        "props": {"text": "Proceed", "variant": "primary"}
                    }
                ]
            }
        }