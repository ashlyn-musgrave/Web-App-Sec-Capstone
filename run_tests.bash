#!/bin/bash

# Exits script if any command returns an error
set -e

# Runs all unittests in test file
echo "Running unittests."
docker compose exec web python -m unittest discover -s tests -v

echo "All tests completed successfully!"