import type {
  ConvergedSimulationResult,
  SimulationHistoryDetail,
  SimulationHistoryError,
  SimulationHistoryItem,
  SimulationHistoryPage,
  SimulationHistoryResponse,
  SimulationLoad,
  SimulationRun,
  SimulationRunError,
} from '#/types/simulation';

import { apiCall } from '#/api/generated/client';
import {
  DEFAULT_LOAD_FACTOR,
  FIXED_CASE_ID,
  isValidLoadFactor,
  SIMULATION_HISTORY_FAILURES,
  THREE_BUS_CASE_ID,
} from '#/types/simulation';

const requestTimeout = 10_000;
const runIdPattern = /^[\da-f]{8}(?:-[\da-f]{4}){3}-[\da-f]{12}$/i;
const errorByStatus: Partial<Record<number, SimulationRunError>> = {
  400: 'invalidInput',
  401: 'loginRequired',
  403: 'forbidden',
  404: 'unknownCase',
  413: 'payloadTooLarge',
  415: 'unsupportedMediaType',
  503: 'unavailable',
  504: 'timeout',
};

function isRecord(value: unknown): value is Record<string, unknown> {
  return !!value && typeof value === 'object' && !Array.isArray(value);
}

function hasExpectedRows(
  value: unknown,
  ids: readonly string[],
  measurement: string,
) {
  return (
    Array.isArray(value) &&
    value.length === ids.length &&
    ids.every((id) =>
      value.some(
        (row) =>
          isRecord(row) &&
          row.id === id &&
          typeof row[measurement] === 'number' &&
          Number.isFinite(row[measurement]),
      ),
    )
  );
}

function isFixedCaseResult(value: unknown): value is ConvergedSimulationResult {
  return (
    isRecord(value) &&
    value.caseId === FIXED_CASE_ID &&
    value.converged === true &&
    typeof value.runId === 'string' &&
    runIdPattern.test(value.runId) &&
    hasExpectedRows(value.buses, ['BUS-SLACK', 'BUS-LOAD'], 'voltagePu') &&
    hasExpectedRows(value.lines, ['LINE-1'], 'loadingPercent')
  );
}

function isLoadSnapshot(value: unknown): value is SimulationLoad[] {
  return (
    Array.isArray(value) &&
    value.length === 2 &&
    ['BUS-A', 'BUS-B'].every((id) =>
      value.some(
        (load) =>
          isRecord(load) &&
          Object.keys(load).length === 3 &&
          load.busId === id &&
          typeof load.pMw === 'number' &&
          load.pMw >= 0 &&
          load.pMw <= 2 &&
          typeof load.qMvar === 'number' &&
          load.qMvar >= 0 &&
          load.qMvar <= 0.6,
      ),
    )
  );
}

function isHistoryItem(value: unknown): value is SimulationHistoryItem {
  return (
    isRecord(value) &&
    typeof value.runId === 'string' &&
    runIdPattern.test(value.runId) &&
    (value.caseId === FIXED_CASE_ID
      ? !('loads' in value) && isValidLoadFactor(value.loadFactor)
      : value.caseId === THREE_BUS_CASE_ID &&
        !('loadFactor' in value) &&
        isLoadSnapshot(value.loads)) &&
    typeof value.createdAt === 'string' &&
    value.createdAt.endsWith('Z') &&
    Number.isFinite(Date.parse(value.createdAt)) &&
    (value.status === 'SUCCESS'
      ? value.errorCode === undefined
      : value.errorCode === value.status &&
        SIMULATION_HISTORY_FAILURES.some((status) => status === value.status))
  );
}

function isHistoryPage(
  value: unknown,
  page: number,
  pageSize: number,
): value is SimulationHistoryPage {
  return (
    isRecord(value) &&
    Array.isArray(value.data) &&
    value.data.length <= pageSize &&
    value.data.every((item) => isHistoryItem(item) && !('result' in item)) &&
    typeof value.hasNext === 'boolean' &&
    typeof value.totalElements === 'number' &&
    Number.isSafeInteger(value.totalElements) &&
    value.totalElements >= value.data.length &&
    typeof value.totalPages === 'number' &&
    Number.isSafeInteger(value.totalPages) &&
    value.totalPages === Math.ceil(value.totalElements / pageSize) &&
    value.hasNext === (page + 1 < value.totalPages) &&
    (value.data.length === 0 || page < value.totalPages)
  );
}

function isHistoryDetail(value: unknown): value is SimulationHistoryDetail {
  const result = isRecord(value) ? value.result : undefined;
  if (!isHistoryItem(value)) return false;
  if (value.status !== 'SUCCESS') return result === undefined;
  if (
    !isRecord(result) ||
    typeof result.runId !== 'string' ||
    result.runId.toLowerCase() !== value.runId.toLowerCase()
  ) {
    return false;
  }
  if (value.caseId === FIXED_CASE_ID) {
    return (
      isFixedCaseResult(result) &&
      !('loads' in result) &&
      result.loadFactor === value.loadFactor
    );
  }
  const loads = result.loads;
  return (
    result.caseId === THREE_BUS_CASE_ID &&
    result.converged === true &&
    !('loadFactor' in result) &&
    isLoadSnapshot(loads) &&
    value.loads.every(({ busId, pMw, qMvar }) =>
      loads.some((row) => row.busId === busId && row.pMw === pMw && row.qMvar === qMvar),
    ) &&
    hasExpectedRows(result.buses, ['BUS-SLACK', 'BUS-A', 'BUS-B'], 'voltagePu') &&
    hasExpectedRows(result.lines, ['LINE-1', 'LINE-2'], 'loadingPercent')
  );
}

const historyErrorByStatus: Partial<Record<number, SimulationHistoryError>> = {
  400: 'invalidInput',
  401: 'loginRequired',
  403: 'forbidden',
  404: 'notFound',
  504: 'timeout',
};

async function readHistory<T>(
  request: Promise<{ data: unknown; status: number }>,
  isExpected: (data: unknown) => data is T,
): Promise<SimulationHistoryResponse<T>> {
  try {
    const { data, status } = await request;
    if (status === 200 && isExpected(data)) return data;
    return { error: 'failed' };
  } catch (error: unknown) {
    const response = isRecord(error) ? error.response : undefined;
    const status = isRecord(response) ? response.status : undefined;
    if (typeof status === 'number') {
      return { error: historyErrorByStatus[status] ?? 'failed' };
    }
    const timedOut =
      isRecord(error) &&
      (error.code === 'ECONNABORTED' || error.code === 'ETIMEDOUT');
    return { error: timedOut ? 'timeout' : 'failed' };
  }
}

export function listSimulationHistory(
  page: number,
  pageSize: number,
  signal: AbortSignal,
): Promise<SimulationHistoryResponse<SimulationHistoryPage>> {
  return readHistory(
    apiCall(
      'get',
      '/api/simulation/history',
      { query: { page, pageSize }, signal, skipErrorHandler: true },
      { responseReturn: 'raw', timeout: requestTimeout },
    ),
    (data): data is SimulationHistoryPage => isHistoryPage(data, page, pageSize),
  );
}

export function getSimulationHistoryDetail(
  runId: string,
  signal: AbortSignal,
): Promise<SimulationHistoryResponse<SimulationHistoryDetail>> {
  return readHistory(
    apiCall(
      'get',
      '/api/simulation/history/{runId}',
      { params: { runId }, signal, skipErrorHandler: true },
      { responseReturn: 'raw', timeout: requestTimeout },
    ),
    (data): data is SimulationHistoryDetail =>
      isHistoryDetail(data) && data.runId.toLowerCase() === runId.toLowerCase(),
  );
}

export async function runFixedCase(
  signal: AbortSignal,
  loadFactor?: number,
): Promise<SimulationRun> {
  const controller = new AbortController();
  const cancel = () => controller.abort();
  if (signal.aborted) return { error: 'failed' };
  if (loadFactor !== undefined && !isValidLoadFactor(loadFactor)) {
    return { error: 'invalidInput' };
  }
  const payload = { caseId: FIXED_CASE_ID, loadFactor };
  const expectedLoadFactor = loadFactor ?? DEFAULT_LOAD_FACTOR;
  signal.addEventListener('abort', cancel, { once: true });

  let timer: ReturnType<typeof setTimeout> | undefined;
  // The page deadline also covers time spent refreshing an expired token.
  const deadline = new Promise<SimulationRun>((resolve) => {
    timer = setTimeout(() => {
      resolve({ error: 'timeout' });
      controller.abort();
    }, requestTimeout);
  });

  try {
    const response = apiCall(
      'post',
      '/api/simulation/run',
      {
        body: JSON.stringify(payload),
        headers: { 'Content-Type': 'application/json' },
        signal: controller.signal,
        skipErrorHandler: true,
      },
      { responseReturn: 'raw', timeout: requestTimeout },
    ).then(({ data, status }): SimulationRun =>
      status === 200 &&
      isFixedCaseResult(data) &&
      (data.loadFactor === expectedLoadFactor ||
        // Omitted runs also support the Sprint 1 response shape.
        (loadFactor === undefined && data.loadFactor === undefined))
        ? data
        : { error: 'failed' },
    );
    return await Promise.race([response, deadline]);
  } catch (error: unknown) {
    const response = isRecord(error) ? error.response : undefined;
    const status = isRecord(response) ? response.status : undefined;
    if (status === 422 && isRecord(response)) {
      const data = response.data;
      if (
        isRecord(data) &&
        isRecord(data.error) &&
        data.error.code === 'NOT_CONVERGED'
      ) {
        return { converged: false };
      }
    }
    if (typeof status === 'number') {
      return { error: errorByStatus[status] ?? 'failed' };
    }
    const timedOut =
      isRecord(error) &&
      (error.code === 'ECONNABORTED' || error.code === 'ETIMEDOUT');
    return { error: timedOut ? 'timeout' : 'failed' };
  } finally {
    clearTimeout(timer);
    signal.removeEventListener('abort', cancel);
  }
}
