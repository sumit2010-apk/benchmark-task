#!/bin/bash
set -e

# pytest is already installed in the Docker image.
pytest /tests/test_outputs.py -rA

echo 1 > /app/reward.txt