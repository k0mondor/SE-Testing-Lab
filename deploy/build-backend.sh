#!/usr/bin/env bash
set -euo pipefail
cd /buildroot/deliverable/core/src
args=(-B -ntp -Dpkg.package.phase=none -Dmaven.gitcommitid.skip=true -Dmaven.source.skip=true -Daether.connector.connectTimeout=15000 -Daether.connector.requestTimeout=30000)
# netty-mqtt is outside the core reactor but core integrations depend on it.
mvn "${args[@]}" -Dmaven.test.skip=true -pl common/util -am install
mvn "${args[@]}" -Dmaven.test.skip=true -f /buildroot/deliverable/connectivity/src/netty-mqtt/pom.xml install
# Generate actual DAO test-support classes without running the test suites.
mvn "${args[@]}" -Dmaven.test.skip=true -pl dao -am install
mvn "${args[@]}" -DskipTests -f dao/pom.xml install
# This Windows packaging helper is declared even for the Linux application.
mvn "${args[@]}" dependency:get -Dartifact=com.sun.winsw:winsw:2.0.1:exe:bin -DremoteRepositories=jenkins::default::https://repo.jenkins-ci.org/public/ -Dtransitive=false
mvn "${args[@]}" dependency:get -Dartifact=com.sun.winsw:winsw:2.0.1:pom -DremoteRepositories=jenkins::default::https://repo.jenkins-ci.org/public/ -Dtransitive=false
cp /root/.m2/repository/com/sun/winsw/winsw/2.0.1/winsw-2.0.1-bin.exe /tmp/winsw.exe
cp /root/.m2/repository/com/sun/winsw/winsw/2.0.1/winsw-2.0.1.pom /tmp/winsw.pom
mvn "${args[@]}" install:install-file -Dfile=/tmp/winsw.exe -DpomFile=/tmp/winsw.pom -Dclassifier=bin -Dpackaging=exe
mvn "${args[@]}" -Dmaven.test.skip=true install
# Patch only malformed image payloads in the internal startup data, with backups.
node /tools/repair-widget-images.mjs /buildroot/deliverable/core/src/application/src/main/data/json
