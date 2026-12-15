#!/usr/bin/env bash
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
core=app/deliverable/core/src
evidence=records/sprint-1/B1/20261214-local
scratch=$(mktemp -d)
mkdir -p "$scratch/src/main/java" "$scratch/src/test/java"
jar cf "$scratch/common-data.jar" -C "$core/common/data/target/classes" .
for name in JwtTokenFactory JwtSettingsService UserPermissionsService JwtExpiredTokenException AccessJwtToken UserPrincipal SecurityUser; do
    cp "$(find "$core/application/src/main" -name "$name.java")" "$scratch/src/main/java/"
done
cp "$core/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java" "$scratch/src/test/java/"
cp "$evidence/jwt-focused-pom.xml" "$scratch/pom.xml"
mvn -B -ntp -f "$scratch/pom.xml" test
