#!/bin/bash
# Run this script to start both backend and frontend locally

echo "Starting Resume Generator..."

# Start backend
echo "Starting backend server on port 5000..."
cd backend
python app.py &
BACKEND_PID=$!

# Start frontend
echo "Starting frontend server on port 3000..."
cd ../frontend
npm run dev &
FRONTEND_PID=$!

echo ""
echo "=================================="
echo "Resume Generator is Running!"
echo "=================================="
echo ""
echo "Frontend: http://localhost:3000"
echo "Backend:  http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
