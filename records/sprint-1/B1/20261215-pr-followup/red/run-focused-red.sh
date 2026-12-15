#!/usr/bin/env bash
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
evidence=records/sprint-1/B1/20261215-pr-followup/red
core=app/deliverable/core/src/application/src
scratch=$(mktemp -d)
mkdir -p "$scratch/src/main/java" "$scratch/src/test/java"
cp records/sprint-1/B1/20261214-local/focused-pom.xml "$scratch/pom.xml"
cp "$core/main/java/com/sconnect/server/controller/SimulationController.java" \
   "$core/main/java/com/sconnect/server/service/simulation/SimulationClient.java" \
   "$scratch/src/main/java/"
cp "$evidence/G0ContractRedTest.java" "$scratch/src/test/java/"
mvn -B -ntp -f "$scratch/pom.xml" -Dtest=G0ContractRedTest test
