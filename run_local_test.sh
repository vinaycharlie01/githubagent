#!/bin/bash

# Local Testing Script for GitHub Issue Solver Agent
# This script helps you test the agent locally step by step

set -e  # Exit on error

echo "🧪 GitHub Issue Solver Agent - Local Testing Script"
echo "=================================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_info() {
    echo "ℹ️  $1"
}

# Step 1: Check Python version
echo "Step 1: Checking Python version..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    print_success "Python $PYTHON_VERSION found"
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_VERSION=$(python --version | cut -d' ' -f2)
    print_success "Python $PYTHON_VERSION found"
    PYTHON_CMD="python"
else
    print_error "Python not found. Please install Python 3.9+"
    exit 1
fi
echo ""

# Step 2: Check virtual environment
echo "Step 2: Checking virtual environment..."
if [ -d "venv" ]; then
    print_success "Virtual environment exists"
else
    print_warning "Virtual environment not found. Creating one..."
    $PYTHON_CMD -m venv venv
    print_success "Virtual environment created"
fi
echo ""

# Step 3: Activate virtual environment
echo "Step 3: Activating virtual environment..."
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
    print_success "Virtual environment activated (Unix/Mac)"
elif [ -f "venv/Scripts/activate" ]; then
    source venv/Scripts/activate
    print_success "Virtual environment activated (Windows)"
else
    print_error "Could not find activation script"
    exit 1
fi
echo ""

# Step 4: Install dependencies
echo "Step 4: Installing dependencies..."
if pip install -r requirements.txt > /dev/null 2>&1; then
    print_success "Dependencies installed"
else
    print_error "Failed to install dependencies"
    exit 1
fi
echo ""

# Step 5: Check .env file
echo "Step 5: Checking configuration..."
if [ -f ".env" ]; then
    print_success ".env file exists"
    
    # Check for required variables
    if grep -q "WATSONX_API_KEY=your_" .env; then
        print_warning ".env file contains placeholder values"
        print_info "Please edit .env with your actual credentials"
        echo ""
        read -p "Have you updated .env with real credentials? (y/n) " -n 1 -r
        echo ""
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            print_error "Please update .env file first"
            exit 1
        fi
    fi
else
    print_warning ".env file not found. Creating from template..."
    cp .env.example .env
    print_info "Please edit .env with your credentials"
    exit 1
fi
echo ""

# Step 6: Validate configuration
echo "Step 6: Validating configuration..."
if $PYTHON_CMD -c "from config import config; config.validate(); print('Configuration valid')" 2>&1 | grep -q "Configuration valid"; then
    print_success "Configuration is valid"
else
    print_error "Configuration validation failed"
    print_info "Check your .env file credentials"
    exit 1
fi
echo ""

# Step 7: Run simple test
echo "Step 7: Running simple test..."
echo "This will test the agent with a sample issue (no GitHub required)"
echo "Expected time: 30-60 seconds"
echo ""
read -p "Press Enter to start the test..."
echo ""

if $PYTHON_CMD test_simple.py; then
    echo ""
    print_success "Test completed successfully!"
    echo ""
    print_info "Check test_solution.json for the full output"
else
    echo ""
    print_error "Test failed"
    echo ""
    print_info "Troubleshooting:"
    print_info "1. Verify WatsonX credentials in .env"
    print_info "2. Check internet connection"
    print_info "3. Review error messages above"
    exit 1
fi

echo ""
echo "=================================================="
echo "🎉 Local testing completed!"
echo "=================================================="
echo ""
echo "Next steps:"
echo "1. Review test_solution.json for the generated solution"
echo "2. Try other examples: python example_orchestrate_usage.py"
echo "3. Test with GitHub: python agent.py <issue_number>"
echo "4. Read LOCAL_TESTING_GUIDE.md for more testing options"
echo ""


