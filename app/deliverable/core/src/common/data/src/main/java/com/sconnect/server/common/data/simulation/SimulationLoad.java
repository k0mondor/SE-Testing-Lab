package com.sconnect.server.common.data.simulation;

import java.io.Serializable;

/** One load snapshot for the fixed three-bus case. Values are independent active/reactive demands. */
public record SimulationLoad(String busId, double pMw, double qMvar) implements Serializable {
}
