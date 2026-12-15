#!/usr/bin/env bash
set -euo pipefail
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
root="$(cd "$script_dir/../../../.." && pwd)"
cd "$root"
core=app/deliverable/core/src/application/src
scratch=$(mktemp -d)
mkdir -p "$scratch/src/main/java" "$scratch/src/test/java"
cp "$script_dir/focused-pom.xml" "$scratch/pom.xml"
cp "$core/main/java/com/sconnect/server/controller/SimulationController.java" \
   "$core/main/java/com/sconnect/server/service/simulation/SimulationClient.java" \
   "$scratch/src/main/java/"
cp "$core/test/java/com/sconnect/server/controller/SimulationControllerTest.java" \
   "$core/test/java/com/sconnect/server/service/simulation/SimulationClientTest.java" \
   "$scratch/src/test/java/"
mvn -B -ntp -f "$scratch/pom.xml" -Dtest=SimulationControllerTest,SimulationClientTest test
