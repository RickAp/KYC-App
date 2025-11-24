#!/bin/bash

echo "=== KYC Verification System Setup ==="
echo ""

if [ ! -f .env ]; then
    echo "Creating .env file from example..."
    cp env.example .env
    echo "✓ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your MongoDB Atlas URI"
    echo ""
else
    echo "✓ .env file already exists"
fi

echo "Starting Docker containers..."
docker-compose up --build -d

echo ""
echo "Waiting for services to be ready..."
sleep 10

echo ""
echo "Loading sample data..."
docker-compose exec -T backend python seed_data.py

echo ""
echo "=== Setup Complete! ==="
echo ""
echo "Frontend: http://localhost:3000"
echo "Backend:  http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo ""

