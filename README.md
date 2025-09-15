Instructions for our team members:



# Project Setup Instructions

1. Clone the repository:
```bash
git clone https://github.com/deepankar9973/genui-loan-poc.git
cd genui-loan-poc
Set up backend:
Bash

# Create and activate virtual environment
python -m venv backend/venv
source backend/venv/bin/activate  # For Mac/Linux
# OR
# backend\venv\Scripts\activate  # For Windows

# Install dependencies
pip install -r backend/requirements.txt
Set up frontend:
Bash

cd frontend
npm install
Branch usage:
main: stable, production code
test: development and testing
Development workflow:
Bash

# Get latest changes
git checkout test
git pull origin main

# Make your changes in test branch
# When ready to commit:
git add .
git commit -m "Your commit message"
git push origin test
text


3. **Additional Information to Share**:
- Any environment variables they need (.env file contents)
- Local setup requirements (Python version, Node.js version)
- How to run the project locally
- Any API keys or credentials they need
- Code review process
- Branch naming conventions
- Commit message guidelines

Would you like me to:
1. Provide more detailed setup instructions?
2. Add specific guidelines for your project?
3. Create a proper README.md with all this information?



