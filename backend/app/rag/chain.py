from langchain_community.llms import Ollama
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain.chains import LLMChain
from langchain.schema import Document
import json
import os

class UIGenerationChain:
    def __init__(self):
        print(">>> Initialized UIGenerationChain correctly")
        # Initialize LLM
        self.llm = Ollama(model="llama2")
        
        # Initialize embeddings and vector store
        self.embeddings = HuggingFaceEmbeddings()
        self.vectorstore = self._initialize_vectorstore()
        
        # Load components and create prompt templates
        self.components = self._load_components()
        self.analyze_prompt = self._create_analyze_prompt()
        self.ui_prompt = self._create_ui_prompt()
        
        # Create chains
        self.analyze_chain = LLMChain(llm=self.llm, prompt=self.analyze_prompt)
        self.ui_chain = LLMChain(llm=self.llm, prompt=self.ui_prompt)

    def _initialize_vectorstore(self):
        # Sample financial guidelines and information
        documents = [
            "Monthly expenses should be tracked across categories like food, utilities, and transportation.",
            "Savings rate is calculated as (income - expenses) / income * 100.",
            "Budget allocation should follow the 50/30/20 rule: 50% needs, 30% wants, 20% savings.",
            "Emergency fund should cover 3-6 months of expenses.",
            "Track recurring expenses separately from one-time expenses.",
            "Investment portfolio should be diversified across different asset classes.",
            "Credit utilization should stay below 30% of available credit.",
            "Review and adjust budget allocations quarterly.",
            "Monitor expense trends over time to identify areas for optimization.",
            "Compare current month expenses with previous month and same month last year."
        ]
        
        # Convert to document objects
        docs = [
            Document(
                page_content=text,
                metadata={"source": "financial_guidelines", "index": i}
            ) for i, text in enumerate(documents)
        ]
        
        # Create and return the vector store
        return Chroma.from_documents(
            documents=docs,
            embedding=self.embeddings,
            collection_name="financial_guidelines",
            persist_directory="./chroma_db"
        )

    def _load_components(self):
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

    def _create_analyze_prompt(self):
        template = """You are a financial analysis expert.
        
        Task: Analyze the user's financial query and determine the appropriate visualization strategy.
        
        User Profile:
        {user_data}
        
        User Query: {user_request}
        
        Requirements:
        1. Determine what financial data is needed
        2. Consider user's technical familiarity
        3. Consider preferred view type
        4. Identify time period of interest
        
        The response should be a valid JSON object with this structure:
        {
          "data_needed": ["expenses", "income", "savings"],
          "time_period": "current_month",
          "visualization_type": "detailed|visual",
          "focus_areas": ["specific_categories"],
          "metrics_needed": ["total_expenses", "savings_rate"]
        }

        Important: Respond ONLY with the JSON object, no additional text.
        """
        return ChatPromptTemplate.from_template(template)

    def _create_ui_prompt(self):
        template = """You are a financial UI/UX expert.
        
        Task: Generate a UI layout for financial data visualization based on the following information.
        
        User Profile:
        {user_data}
        
        Analysis Results:
        {analysis}
        
        Financial Data:
        {financial_data}
        
        Available Components:
        {components}
        
        Requirements:
        1. Generate ONLY valid JSON
        2. Root component must be "Page"
        3. Use appropriate visualization components based on user preference
        4. Include relevant metrics and summaries
        5. Follow user's preferred view type (detailed vs visual)
        
        For detailed view, include:
        - Detailed metrics cards
        - Tabular data
        - Expense breakdown
        
        For visual view, include:
        - Summary metrics
        - Pie charts
        - Progress indicators
        
        The response should be a valid JSON object matching the component structure.
        Important: Respond ONLY with the JSON object, no additional text.
        """
        return ChatPromptTemplate.from_template(template)

    async def search_before_asking(self, query: str) -> dict:
        """
        Search for relevant financial information before processing the query.
        
        Args:
            query (str): The user's search query
            
        Returns:
            dict: Search results and context
        """
        try:
            # Search the vector store
            search_results = self.vectorstore.similarity_search(
                query,
                k=3  # Get top 3 most relevant results
            )
            
            # Format the results
            context = {
                "relevant_info": [
                    {
                        "content": doc.page_content,
                        "metadata": doc.metadata
                    } for doc in search_results
                ],
                "query": query
            }
            
            return context
            
        except Exception as e:
            print(f"Error in search: {str(e)}")
            return {"error": str(e)}

    async def generate_ui(self, user_request: str, user_data: dict, financial_data: dict):
        print(">>> Inside generate_ui, received args:", user_request, user_data, financial_data)
        print(">>> Method signature:", inspect.signature(self.generate_ui))
        """
        Generate UI configuration based on user request and data.
        
        Args:
            user_request (str): The user's prompt/request
            user_data (dict): User profile and preferences
            financial_data (dict): Financial data to visualize
        """
        try:
            # First, search for relevant context
            search_context = await self.search_before_asking(user_request)
            
            # Analyze the query
            analysis_input = {
                "user_request": user_request,
                "user_data": json.dumps(user_data, indent=2)
            }
            analysis = await self.analyze_chain.ainvoke(analysis_input)
            
            # Generate UI based on analysis
            ui_input = {
                "user_data": json.dumps(user_data, indent=2),
                "analysis": json.dumps(analysis, indent=2),
                "financial_data": json.dumps(financial_data, indent=2),
                "components": json.dumps(self.components, indent=2)
            }
            
            response = await self.ui_chain.ainvoke(ui_input)
            
            try:
                if isinstance(response, dict):
                    return response
                return json.loads(response)
            except (json.JSONDecodeError, TypeError):
                print("Failed to parse LLM response, using fallback")
                return self._get_default_ui(user_data, financial_data)
                
        except Exception as e:
            print(f"Error in generate_ui: {str(e)}")
            return self._get_default_ui(user_data, financial_data)

    def _get_default_ui(self, user_data: dict, financial_data: dict):
        """Fallback UI configuration based on user preference"""
        is_detailed = user_data.get('preferred_view') == 'detailed'
        
        if is_detailed:
            return {
                "name": "Page",
                "props": {
                    "children": [
                        {
                            "name": "MetricsCards",
                            "props": {
                                "metrics": [
                                    {"label": "Total Expenses", "value": f"₹{financial_data['total_expenses']:,.2f}"},
                                    {"label": "Savings", "value": f"₹{financial_data['savings']:,.2f}"}
                                ]
                            }
                        },
                        {
                            "name": "Table",
                            "props": {
                                "data": financial_data['expenses'],
                                "title": "Expense Breakdown"
                            }
                        }
                    ]
                }
            }
        else:
            return {
                "name": "Page",
                "props": {
                    "children": [
                        {
                            "name": "MetricsCards",
                            "props": {
                                "metrics": [
                                    {"label": "Total Expenses", "value": f"₹{financial_data['total_expenses']:,.2f}"},
                                    {"label": "Savings", "value": f"₹{financial_data['savings']:,.2f}"}
                                ]
                            }
                        },
                        {
                            "name": "PieChart",
                            "props": {
                                "data": financial_data['expenses'],
                                "title": "Expense Distribution"
                            }
                        }
                    ]
                }
            }