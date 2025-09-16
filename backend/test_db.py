import os
from dotenv import load_dotenv
from supabase import create_client
from datetime import datetime

# Load environment variables
load_dotenv()

# Get and verify environment variables
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

def calculate_totals(expenses):
    return sum(float(amount) for amount in expenses.values())

def calculate_percentage(amount, total):
    return (float(amount) / float(total)) * 100

def fetch_and_display_data():
    try:
        # Verify environment variables
        if not SUPABASE_URL or not SUPABASE_KEY:
            print("Error: Missing environment variables")
            print(f"SUPABASE_URL exists: {bool(SUPABASE_URL)}")
            print(f"SUPABASE_KEY exists: {bool(SUPABASE_KEY)}")
            return

        print("\nConnecting to Supabase...")
        print(f"Using URL: {SUPABASE_URL}")
        supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
        
        query = supabase.table('users').select("*").execute()
        users = query.data

        for user in users:
            print(f"\n{'='*60}")
            print(f"User Profile: {user['name']}")
            print(f"Category: {user['income_category']} | Tech Familiarity: {user['tech_familiarity']}")
            print(f"Preferred View: {user['preferred_view']}")
            
            financials = supabase.table('monthly_finances')\
                .select("*")\
                .eq('user_id', user['id'])\
                .order('month', desc=True)\
                .execute()
            
            if financials.data:
                previous_total = None
                
                for record in financials.data:
                    print(f"\nMonth: {record['month']}")
                    print(f"Income: ₹{float(record['income']):,.2f}")
                    
                    # Calculate totals
                    total_expenses = calculate_totals(record['expenses'])
                    savings = float(record['income']) - total_expenses
                    savings_rate = (savings / float(record['income'])) * 100
                    
                    print("\nExpense Breakdown:")
                    print(f"{'Category':<15} {'Amount':>12} {'% of Income':>12}")
                    print("-" * 42)
                    
                    # Sort expenses by amount
                    sorted_expenses = sorted(
                        record['expenses'].items(),
                        key=lambda x: float(x[1]),
                        reverse=True
                    )
                    
                    for category, amount in sorted_expenses:
                        percentage = calculate_percentage(amount, record['income'])
                        print(f"{category.title():<15} ₹{float(amount):>10,.2f} {percentage:>11.1f}%")
                    
                    print("-" * 42)
                    print(f"{'Total Expenses':<15} ₹{total_expenses:>10,.2f} {(total_expenses/float(record['income'])*100):>11.1f}%")
                    print(f"{'Savings':<15} ₹{savings:>10,.2f} {savings_rate:>11.1f}%")
                    
                    # Month over month comparison
                    if previous_total is not None:
                        change = ((total_expenses - previous_total) / previous_total) * 100
                        print(f"\nMonth-over-Month Change: {change:+.1f}%")
                    
                    previous_total = total_expenses
            
            print(f"{'='*60}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # First verify .env file exists
    if not os.path.exists('.env'):
        print("Error: .env file not found!")
        print("Current directory:", os.getcwd())
        exit(1)
        
    # Print current working directory
    print("Current directory:", os.getcwd())
    print("Checking .env file...")
    
    # Try to read .env file
    try:
        with open('.env', 'r') as f:
            print(".env file found and readable")
            # Don't print contents as they contain sensitive information
    except Exception as e:
        print(f"Error reading .env file: {e}")
        exit(1)
        
    fetch_and_display_data()