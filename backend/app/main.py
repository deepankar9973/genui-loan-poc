from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .llm.chain import UIGenerationChain
import random
import json
try:
    from .config.database import supabase
except ImportError as e:
    print(f"Error importing supabase: {e}")
    raise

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
    user_id: str

# UI Components for Financial Data
UI_VARIATIONS = {
    "detailed_view": {
        "name": "Page",
        "props": {
            "children": [
                {
                    "name": "Card",
                    "props": {
                        "children": [
                            {
                                "name": "Table",
                                "props": {
                                    "columns": ["Category", "Amount", "Percentage"],
                                    "data": []  # Will be filled with actual data
                                }
                            },
                            {
                                "name": "DetailedMetrics",
                                "props": {
                                    "metrics": []  # Will be filled with actual metrics
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    "visual_view": {
        "name": "Page",
        "props": {
            "children": [
                {
                    "name": "Card",
                    "props": {
                        "children": [
                            {
                                "name": "PieChart",
                                "props": {
                                    "data": []  # Will be filled with expense data
                                }
                            },
                            {
                                "name": "MetricsCards",
                                "props": {
                                    "metrics": []  # Will be filled with key metrics
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    "themes": [
        {"bg": "bg-white", "text": "text-gray-900"},
        {"bg": "bg-gray-100", "text": "text-gray-800"},
        {"bg": "bg-gray-800", "text": "text-white"}
    ]
}

def process_financial_data(financial_data, query_type="monthly"):
    """Process financial data based on query type"""
    try:
        expenses = financial_data['expenses']
        total = sum(float(amount) for amount in expenses.values())
        
        processed_data = {
            "expenses": [
                {
                    "category": category,
                    "amount": float(amount),
                    "percentage": (float(amount) / total) * 100
                }
                for category, amount in expenses.items()
            ],
            "total_expenses": total,
            "income": float(financial_data['income']),
            "savings": float(financial_data['income']) - total
        }
        
        return processed_data
    except Exception as e:
        print(f"Error processing financial data: {e}")
        return None

@app.post("/generate-ui")
async def generate_ui_endpoint(request: UserRequest):
    try:
        print(">>> Creating UIGenerationChain instance")
        print(">>> ui_chain.generate_ui:", ui_chain.generate_ui)
        print(">>> Method signature:", inspect.signature(ui_chain.generate_ui))
        print(f"Received request with user_id: {request.user_id} and prompt: {request.prompt}")
        
        # Fetch user data
        user = supabase.table('users').select("*").eq('id', request.user_id).single().execute()
        print(f"Fetched user data: {user.data}")
        
        if not user.data:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Fetch financial data
        financials = supabase.table('monthly_finances')\
            .select("*")\
            .eq('user_id', request.user_id)\
            .order('month', desc=True)\
            .limit(1)\
            .execute()
        print(f"Fetched financial data: {financials.data}")
            
        if not financials.data:
            raise HTTPException(status_code=404, detail="No financial data found")
            
        # Process financial data
        processed_data = process_financial_data(financials.data[0])
        print(f"Processed financial data: {processed_data}")
        
        if processed_data is None:
            raise HTTPException(status_code=500, detail="Failed to process financial data")
        
        try:
            print(">>> Calling generate_ui with args:")
            print(">>> prompt:", request.prompt)
            print(">>> user_data:", user.data)
            print(">>> financial_data:", processed_data)
            # Generate UI using the chain with consistent parameter names
            ui_config = await ui_chain.generate_ui(
    user_request=request.prompt,
    user_data=user.data,
    financial_data=processed_data
            )
            print(f"Generated UI config: {json.dumps(ui_config, indent=2)}")
            return ui_config
        except Exception as chain_error:
            print(f"Error in UI chain: {str(chain_error)}")
            raise HTTPException(status_code=500, detail=f"UI generation error: {str(chain_error)}")
            
    except HTTPException as he:
        print(f"HTTP Exception: {str(he)}")
        raise
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        print(f"Error type: {type(e)}")
        import traceback
        print(f"Traceback: {traceback.format_exc()}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/test-data/{user_id}")
async def test_data(user_id: str):
    """Test endpoint to verify data access and processing"""
    try:
        # Test user data
        user = supabase.table('users').select("*").eq('id', user_id).single().execute()
        print(f"Test - User data: {user.data}")
        
        # Test financial data
        financials = supabase.table('monthly_finances')\
            .select("*")\
            .eq('user_id', user_id)\
            .limit(1)\
            .execute()
        print(f"Test - Financial data: {financials.data}")
        
        # Test data processing
        if financials.data:
            processed_data = process_financial_data(financials.data[0])
            print(f"Test - Processed data: {processed_data}")
        
        return {
            "status": "success",
            "user": user.data,
            "financials": financials.data[0] if financials.data else None,
            "processed": processed_data if financials.data else None
        }
    except Exception as e:
        print(f"Test endpoint error: {str(e)}")
        return {
            "status": "error",
            "error": str(e),
            "type": str(type(e))
        }
    
@app.get("/users")
async def get_users():
    try:
        response = supabase.table('users').select("*").execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy"}