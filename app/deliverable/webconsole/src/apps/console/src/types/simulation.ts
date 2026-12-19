export const FIXED_CASE_ID = 'two-bus-20kv-v1';
export const THREE_BUS_CASE_ID = 'three-bus-20kv-v1';
export const FIXED_CASE_PATH = '/simulation/fixed-case';
export const DEFAULT_LOAD_FACTOR = 1;

export function isValidLoadFactor(value: unknown): value is number {
  return (
    typeof value === 'number' &&
    Number.isFinite(value) &&
    value >= 0.5 &&
    value <= 1.5
  );
}

export type SimulationRunError =
  | 'failed'
  | 'forbidden'
  | 'invalidInput'
  | 'loginRequired'
  | 'payloadTooLarge'
  | 'timeout'
  | 'unavailable'
  | 'unknownCase'
  | 'unsupportedMediaType';

export interface ConvergedSimulationResult {
  buses: { id: string; voltagePu: number }[];
  converged: true;
  lines: { id: string; loadingPercent: number }[];
  loadFactor?: number;
  runId: string;
}

export type SimulationResult = ConvergedSimulationResult | { converged: false };

export type SimulationRun = SimulationResult | { error: SimulationRunError };

export const SIMULATION_HISTORY_FAILURES = [
  'INVALID_INPUT',
  'UNKNOWN_CASE',
  'PAYLOAD_TOO_LARGE',
  'UNSUPPORTED_MEDIA_TYPE',
  'NOT_CONVERGED',
  'SIMULATION_BAD_RESPONSE',
  'SIMULATION_UNAVAILABLE',
  'SIMULATION_TIMEOUT',
] as const;

type HistoryFailure = (typeof SIMULATION_HISTORY_FAILURES)[number];

export interface SimulationLoad {
  busId: 'BUS-A' | 'BUS-B';
  pMw: number;
  qMvar: number;
}

type HistoryInput =
  | { caseId: typeof FIXED_CASE_ID; loadFactor: number; loads?: never }
  | { caseId: typeof THREE_BUS_CASE_ID; loadFactor?: never; loads: SimulationLoad[] };

export type SimulationHistoryItem = HistoryInput & {
  createdAt: string;
  runId: string;
} & (
  | { errorCode?: never; status: 'SUCCESS' }
  | { errorCode: HistoryFailure; status: HistoryFailure }
);

export type SimulationHistoryDetail = SimulationHistoryItem & (
  | { result: ConvergedSimulationResult & HistoryInput; status: 'SUCCESS' }
  | { result?: never; status: HistoryFailure }
);

export interface SimulationHistoryPage {
  data: SimulationHistoryItem[];
  hasNext: boolean;
  totalElements: number;
  totalPages: number;
}

export type SimulationHistoryError =
  | 'failed'
  | 'forbidden'
  | 'invalidInput'
  | 'loginRequired'
  | 'notFound'
  | 'timeout';

export type SimulationHistoryResponse<T> = T | { error: SimulationHistoryError };
