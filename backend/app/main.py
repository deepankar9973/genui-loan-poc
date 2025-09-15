from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .llm.chain import UIGenerationChain
import random
import json

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ui_chain = UIGenerationChain()

class UserRequest(BaseModel):
    prompt: str

LOAN_DATA = {
    "min_amount": 5000,
    "max_amount": 75000,
    "default_amount": 20000,
    "step_amount": 1000,
    "tenures": [12, 24, 36, 48, 60],
    "default_tenure": 36,
    "interest_rate": 8.5
}

# UI Components and Variations
UI_VARIATIONS = {
    "amount_inputs": [
        {
            "name": "Slider",
            "props": {
                "id": "loan-amount",
                "label": "Select Loan Amount",
                "min": LOAN_DATA["min_amount"],
                "max": LOAN_DATA["max_amount"],
                "step": LOAN_DATA["step_amount"],
                "defaultValue": LOAN_DATA["default_amount"],
                "unit": "$"
            }
        },
        {
            "name": "Input",
            "props": {
                "id": "loan-amount",
                "label": "Enter Loan Amount",
                "type": "number",
                "min": LOAN_DATA["min_amount"],
                "max": LOAN_DATA["max_amount"],
                "defaultValue": LOAN_DATA["default_amount"],
                "unit": "$",
                "theme": "light"
            }
        }
    ],
    "themes": [
        {"bg": "bg-white", "text": "text-gray-900"},
        {"bg": "bg-gray-100", "text": "text-gray-800"},
        {"bg": "bg-gray-800", "text": "text-white"}
    ],
    "headings": [
        "Choose Your Loan Plan",
        "How much would you like to borrow?",
        "Select Your Loan Amount",
        "Personal Loan Application"
    ],
    "buttons": [
        {"text": "Calculate EMI", "variant": "primary"},
        {"text": "Next Step", "variant": "secondary"},
        {"text": "Check Your Rate", "variant": "primary"},
        {"text": "Proceed", "variant": "primary"}
    ]
}

@app.post("/generate-ui")
async def generate_ui_endpoint(request: UserRequest):
    try:
        print(f"Received prompt: {request.prompt}")
        
        # Randomly select components
        amount_input = random.choice(UI_VARIATIONS["amount_inputs"])
        theme = random.choice(UI_VARIATIONS["themes"])
        heading = random.choice(UI_VARIATIONS["headings"])
        button = random.choice(UI_VARIATIONS["buttons"])

        # Generate dynamic UI configuration
        ui_config = {
            "name": "Page",
            "props": {
                "theme": theme,
                "children": [
                    {
                        "name": "Heading",
                        "props": {
                            "level": 1,
                            "text": heading
                        }
                    },
                    amount_input,
                    {
                        "name": "Button",
                        "props": button
                    }
                ]
            }
        }
        
        # Log the generated UI config
        print(f"Generated UI config: {json.dumps(ui_config, indent=2)}")
        
        return ui_config
        
    except Exception as e:
        print(f"Error generating UI: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}