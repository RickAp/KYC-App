#!/bin/bash

echo "=== Running Backend Tests ==="
docker-compose exec backend pytest -v

echo ""
echo "=== Running Frontend Tests ==="
cd frontend
npm test
cd ..

echo ""
echo "=== All Tests Complete ==="

