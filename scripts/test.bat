@echo off
echo === Running Backend Tests ===
docker-compose exec backend pytest -v

echo.
echo === Running Frontend Tests ===
cd frontend
call npm test
cd ..

echo.
echo === All Tests Complete ===
pause

