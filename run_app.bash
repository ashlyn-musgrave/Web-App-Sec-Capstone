#!/bin/bash

# Exits script if any command returns an error
set -e

# Builds web app with Docker
echo "Starting Docker containers."
docker compose up -d --build