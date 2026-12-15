#!/usr/bin/env bash
# Run from any directory inside this checkout. Set S1_ENDPOINT for the live solver check.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
evidence=records/sprint-1/B1/20261214-local
core=app/deliverable/core/src/application/src
scratch=$(mktemp -d)
mkdir -p "$scratch/src/main/java" "$scratch/src/test/java"
cp "$evidence/focused-pom.xml" "$scratch/pom.xml"
cp "$core/main/java/com/sconnect/server/controller/SimulationController.java" "$core/main/java/com/sconnect/server/service/simulation/SimulationClient.java" "$scratch/src/main/java/"
cp "$core/test/java/com/sconnect/server/controller/SimulationControllerTest.java" "$evidence/SimulationS1IT.java" "$scratch/src/test/java/"
tests=SimulationControllerTest
if [[ -n "${S1_ENDPOINT:-}" ]]; then
    export S1_REFERENCE="$PWD/$evidence/s1-reference.json"
    tests+=,SimulationS1IT
fi
mvn -B -ntp -f "$scratch/pom.xml" "-Dtest=$tests" test
