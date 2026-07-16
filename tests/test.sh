#!/bin/bash

# Ensure the Harbor logging directory exists
mkdir -p /logs/verifier

# Run pytest and generate the required CTRF json report
pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json

# Write the final reward to the correct Harbor logs path
if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi