#!/bin/bash

echo "🧪 Testing Face Recognition Backend"
echo "===================================="
echo ""

# Color codes
GREEN='\033[0;32m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Test 1: Health Check
echo -e "${BLUE}Test 1: Health Check${NC}"
response=$(curl -s http://localhost:8000/)
if [[ $response == *"Face Verification Attendance API is running"* ]]; then
    echo -e "${GREEN}✅ Health check passed${NC}"
else
    echo -e "${RED}❌ Health check failed${NC}"
fi
echo ""

# Test 2: Get Employees
echo -e "${BLUE}Test 2: Get Employees${NC}"
response=$(curl -s http://localhost:8000/employees)
echo "Response: $response"
if [[ $response == *"employees"* ]]; then
    echo -e "${GREEN}✅ Get employees passed${NC}"
else
    echo -e "${RED}❌ Get employees failed${NC}"
fi
echo ""

# Test 3: Check if encodings file exists
echo -e "${BLUE}Test 3: Check Encodings File${NC}"
if [ -f "encodings.pkl" ]; then
    echo -e "${GREEN}✅ encodings.pkl exists${NC}"
    python verify.py
else
    echo -e "${RED}❌ encodings.pkl not found${NC}"
fi
echo ""

echo "===================================="
echo "🎉 All tests completed!"
echo ""
echo "📝 Next steps:"
echo "   1. Test /verify endpoint with Postman"
echo "   2. Check API docs: http://localhost:8000/docs"
echo "   3. View attendance log: cat attendance.csv"
