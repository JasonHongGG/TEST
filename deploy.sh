#!/bin/bash

echo "Starting deployment..."

# Export keys for the build process
export GITHUB_TOKEN="ghp_1234567890abcdef1234567890abcdef123456"
export DATABASE_URL="mongodb+srv://admin:MongoPass123@cluster0.mongodb.net/test"

npm run build
