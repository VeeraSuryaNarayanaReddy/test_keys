#!/bin/bash
GITHUB_TOKEN="ghp_1234567890abcdef1234567890abcdef1234"

echo "Deploying..."
curl -H "Authorization: Bearer \$GITHUB_TOKEN" https://api.github.com/user
