from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from typing import Dict, Any
import json
import os

class UIGenerationChain:
    def __init__(self):
        # Initialize LLM
        self.llm = OllamaLLM(model="llama2")
        
        # Initialize components
        self.components = self._load_components()
        self.prompt = self._create_prompt_template()
        
        # Create the chain using the pipe syntax
        self.chain = self.prompt | self.llm

    def _load_components(self) -> Dict[str, Any]:
        try:
            components_path = os.path.join(
                os.path.dirname(__file__), 
                "../data/components.json"
            )
            with open(components_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print("Components file not found")
            return {"components": []}

    def _create_prompt_template(self) -> ChatPromptTemplate:
        template = """You are a UI/UX expert who generates structured UI layouts in JSON format.
        
        Generate a UI layout for a loan selection screen using these components and data:

        Components: {components}
        User Request: {user_request}
        Loan Data: {loan_data}

        Return ONLY a JSON object with this exact structure:
        {{
          "name": "Page",
          "props": {{
            "children": [
              {{
                "name": string,
                "props": object
              }}
            ]
          }}
        }}
        """
        return ChatPromptTemplate.from_template(template)

    async def generate_ui(self, user_request: str, loan_data: dict) -> Dict[str, Any]:
        try:
            # Prepare the input
            chain_input = {
                "components": json.dumps(self.components, indent=2),
                "user_request": user_request,
                "loan_data": json.dumps(loan_data, indent=2)
            }

            # Generate response
            response = await self.chain.ainvoke(chain_input)
            
            # Try to parse the response
            try:
                if isinstance(response, dict):
                    return response
                if isinstance(response, str):
                    # Try to find and extract JSON from the response
                    start = response.find('{')
                    end = response.rfind('}') + 1
                    if start >= 0 and end > start:
                        json_str = response[start:end]
                        return json.loads(json_str)
                print("Using fallback UI due to invalid response format")
                return self._get_default_ui(loan_data)
            except (json.JSONDecodeError, TypeError) as e:
                print(f"Failed to parse LLM response: {e}")
                return self._get_default_ui(loan_data)
                
        except Exception as e:
            print(f"Error in generate_ui: {str(e)}")
            return self._get_default_ui(loan_data)

    def _get_default_ui(self, loan_data: dict) -> Dict[str, Any]:
        """Fallback UI configuration"""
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