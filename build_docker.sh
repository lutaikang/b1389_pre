#!/bin/bash
NAMESPACE="${1:-codebase_b1389_app}"
docker build -t "$NAMESPACE" .