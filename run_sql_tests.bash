#!/bin/bash

# Exits script if any command returns an error
set -e

# Runs SQL injection unittests
echo "Running SQL injection tests."
docker compose exec web python -m unittest tests.test_sql_injection -v

echo "All SQL injection tests completed successfully!"