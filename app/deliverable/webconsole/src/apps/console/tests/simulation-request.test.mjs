import assert from 'node:assert/strict';
import { registerHooks } from 'node:module';
import test from 'node:test';

const clientModule =
  'data:text/javascript,export const requestClient = { request() { throw new Error("Unexpected request"); } };';
const modules = new Map([
  ['#/api/request', clientModule],
  ['#/api/generated/client', new URL('../src/api/generated/client.ts', import.meta.url).href],
  ['#/types/simulation', new URL('../src/types/simulation.ts', import.meta.url).href],
]);
const { requestClient } = await import(clientModule);
const hooks = registerHooks({
  resolve(specifier, context, nextResolve) {
    return nextResolve(modules.get(specifier) ?? specifier, context);
  },
});
const { getSimulationHistoryDetail, listSimulationHistory, runFixedCase } =
  await import('../src/api/console/simulation.ts');
hooks.deregister();

const validResult = {
  runId: '875273ae-d5c2-45b2-8d09-a69fab2749c6',
  caseId: 'two-bus-20kv-v1',
  converged: true,
  buses: [
    { id: 'BUS-LOAD', voltagePu: 0.9991989968543008 },
    { id: 'BUS-SLACK', voltagePu: 1 },
  ],
  lines: [{ id: 'LINE-1', loadingPercent: 30.16272930776498 }],
};

function coreError(status, data) {
  return { response: { status, data } };
}

test('sends the requested multiplier without rounding and validates the echoed value', async (t) => {
  let responseMultiplier = 0.50001;
  const request = t.mock.method(requestClient, 'request', async () => ({
    data: { ...validResult, loadFactor: responseMultiplier },
    status: 200,
  }));
  const signal = new AbortController().signal;
  const result = await runFixedCase(signal, 0.50001);
  assert.equal(result.loadFactor, 0.50001);
  assert.deepEqual(JSON.parse(request.mock.calls[0].arguments[1].data), {
    caseId: 'two-bus-20kv-v1',
    loadFactor: 0.50001,
  });
  responseMultiplier = 1;
  assert.deepEqual(await runFixedCase(signal, 1.5), { error: 'failed' });
});

test('rejects out-of-range and nonnumeric multipliers before contacting core', async (t) => {
  const request = t.mock.method(requestClient, 'request', async () => ({
    data: validResult,
    status: 200,
  }));
  const signal = new AbortController().signal;
  for (const value of [0.49999, 1.50001, null, false, '1', Infinity, NaN]) {
    assert.deepEqual(await runFixedCase(signal, value), { error: 'invalidInput' });
  }
  assert.equal(request.mock.callCount(), 0);
});

test('posts the fixed case through the authenticated core client', async (t) => {
  const request = t.mock.method(requestClient, 'request', async () => ({
    data: validResult,
    status: 200,
  }));

  const result = await runFixedCase(new AbortController().signal);

  assert.deepEqual(result, validResult);
  assert.equal(request.mock.callCount(), 1);
  const [url, config] = request.mock.calls[0].arguments;
  assert.equal(url, '/simulation/run');
  assert.equal(config.method, 'POST');
  assert.equal(config.data, '{"caseId":"two-bus-20kv-v1"}');
  assert.equal(config.headers['Content-Type'], 'application/json');
  assert.equal(config.responseReturn, 'raw');
  assert.equal(config.skipErrorHandler, true);
  assert.equal(config.timeout, 10_000);
  assert.ok(config.signal instanceof AbortSignal);
});

test('requires the default multiplier when core echoes an omitted input', async (t) => {
  let loadFactor = 1;
  t.mock.method(requestClient, 'request', async () => ({
    data: { ...validResult, loadFactor },
    status: 200,
  }));
  const signal = new AbortController().signal;

  assert.equal((await runFixedCase(signal)).loadFactor, 1);
  for (loadFactor of [1.25, 1.51, '1', null]) {
    assert.deepEqual(await runFixedCase(signal), { error: 'failed' });
  }
});

test('rejects invalid success bodies without displaying a partial result', async (t) => {
  let response;
  t.mock.method(requestClient, 'request', async () => response);

  for (const [status, data] of [
    [201, validResult],
    [200, null],
    [200, { ...validResult, runId: '' }],
    [200, { ...validResult, caseId: 'unknown' }],
    [200, { ...validResult, converged: false }],
    [200, { ...validResult, buses: [validResult.buses[0], validResult.buses[0]] }],
    [200, { ...validResult, lines: [{ id: 'LINE-1', loadingPercent: '30.16' }] }],
  ]) {
    response = { data, status };
    assert.deepEqual(await runFixedCase(new AbortController().signal), {
      error: 'failed',
    });
  }
});

test('maps each core rejection to a page status without returning response text', async (t) => {
  let failure;
  t.mock.method(requestClient, 'request', async () => {
    throw failure;
  });

  for (const [status, error] of [
    [400, 'invalidInput'],
    [401, 'loginRequired'],
    [403, 'forbidden'],
    [404, 'unknownCase'],
    [413, 'payloadTooLarge'],
    [415, 'unsupportedMediaType'],
    [422, 'failed'],
    [502, 'failed'],
    [503, 'unavailable'],
    [504, 'timeout'],
  ]) {
    failure = coreError(status, { message: 'diagnostic detail' });
    assert.deepEqual(await runFixedCase(new AbortController().signal), { error });
  }
  failure = coreError(422, {
    error: { code: 'NOT_CONVERGED', message: 'diagnostic detail' },
  });
  assert.deepEqual(await runFixedCase(new AbortController().signal), {
    converged: false,
  });
});

test('enforces the page deadline even when the shared client is waiting', async (t) => {
  t.mock.timers.enable({ apis: ['setTimeout'] });
  let transportSignal;
  t.mock.method(requestClient, 'request', (_url, config) => {
    transportSignal = config.signal;
    return new Promise(() => {});
  });

  const run = runFixedCase(new AbortController().signal);
  t.mock.timers.tick(10_000);

  assert.deepEqual(await run, { error: 'timeout' });
  assert.equal(transportSignal.aborted, true);
});

test('cancels a pending transport when its page is disposed', async (t) => {
  const page = new AbortController();
  let transportSignal;
  t.mock.method(requestClient, 'request', (_url, config) => {
    transportSignal = config.signal;
    return new Promise((_resolve, reject) => {
      transportSignal.addEventListener('abort', () => reject(transportSignal.reason));
    });
  });

  const run = runFixedCase(page.signal);
  page.abort();

  await run;
  assert.equal(transportSignal.aborted, true);
});

const historyItem = {
  runId: validResult.runId,
  caseId: validResult.caseId,
  loadFactor: 1,
  createdAt: '2026-12-18T08:00:00.123Z',
  status: 'SUCCESS',
};

test('uses server paging and sends the caller signal with both history reads', async (t) => {
  const page = { data: [historyItem], hasNext: false, totalElements: 21, totalPages: 2 };
  const detail = { ...historyItem, result: { ...validResult, loadFactor: 1 } };
  const signal = new AbortController().signal;
  const request = t.mock.method(requestClient, 'request', async (url) => ({
    data: url.endsWith('/history') ? page : detail,
    status: 200,
  }));

  assert.deepEqual(await listSimulationHistory(1, 20, signal), page);
  assert.deepEqual(await getSimulationHistoryDetail(historyItem.runId, signal), detail);
  const [list, single] = request.mock.calls.map(({ arguments: args }) => args);
  assert.equal(list[0], '/simulation/history');
  assert.deepEqual(list[1].params, { page: 1, pageSize: 20 });
  assert.equal(single[0], `/simulation/history/${historyItem.runId}`);
  for (const config of [list[1], single[1]]) {
    assert.equal(config.method, 'GET');
    assert.equal(config.signal, signal);
    assert.equal(config.skipErrorHandler, true);
  }
});

test('rejects inconsistent pagination and accepts a valid empty page past the end', async (t) => {
  let data = { data: [], hasNext: false, totalElements: 1, totalPages: 1 };
  t.mock.method(requestClient, 'request', async () => ({ data, status: 200 }));
  const signal = new AbortController().signal;
  assert.deepEqual(await listSimulationHistory(1, 1, signal), data);

  for (const badPage of [
    { data: [historyItem], hasNext: true, totalElements: 1, totalPages: 1 },
    { data: [historyItem], hasNext: true, totalElements: 1, totalPages: 2 },
    { data: [historyItem, historyItem], hasNext: true, totalElements: 2, totalPages: 2 },
  ]) {
    data = badPage;
    assert.deepEqual(await listSimulationHistory(0, 1, signal), { error: 'failed' });
  }
});

test('compares requested and returned history UUIDs without regard to casing', async (t) => {
  const runId = historyItem.runId.toUpperCase();
  const detail = { ...historyItem, runId, result: { ...validResult, loadFactor: 1 } };
  t.mock.method(requestClient, 'request', async () => ({ data: detail, status: 200 }));

  assert.deepEqual(
    await getSimulationHistoryDetail(runId, new AbortController().signal),
    detail,
  );
});

test('keeps failure details free of results and rejects mismatched success records', async (t) => {
  const failure = { ...historyItem, status: 'NOT_CONVERGED', errorCode: 'NOT_CONVERGED' };
  let data = failure;
  t.mock.method(requestClient, 'request', async () => ({ data, status: 200 }));
  const signal = new AbortController().signal;
  assert.deepEqual(await getSimulationHistoryDetail(historyItem.runId, signal), failure);

  for (const detail of [
    { ...failure, result: validResult },
    { ...failure, errorCode: 'diagnostic detail' },
    { ...historyItem, result: { ...validResult, loadFactor: 1.5 } },
    { ...historyItem, result: { ...validResult, runId: '37e29265-b32d-4039-9004-a95953190398', loadFactor: 1 } },
  ]) {
    data = detail;
    assert.deepEqual(await getSimulationHistoryDetail(historyItem.runId, signal), { error: 'failed' });
  }
});

test('maps authentication and detail visibility errors without exposing server messages', async (t) => {
  let status;
  t.mock.method(requestClient, 'request', async () => {
    throw coreError(status, { error: { code: 'internal', message: 'diagnostic detail' } });
  });
  const signal = new AbortController().signal;
  for (const [http, error] of [[401, 'loginRequired'], [403, 'forbidden'], [404, 'notFound'], [500, 'failed']]) {
    status = http;
    assert.deepEqual(await getSimulationHistoryDetail(historyItem.runId, signal), { error });
  }
});

const threeItem = {
  caseId: 'three-bus-20kv-v1',
  createdAt: historyItem.createdAt,
  loads: [
    { busId: 'BUS-A', pMw: 0, qMvar: 0.6 },
    { busId: 'BUS-B', pMw: 2, qMvar: 0 },
  ],
  runId: '37e29265-b32d-4039-9004-a95953190398',
  status: 'SUCCESS',
};

test('reads both models on one history page and rejects malformed snapshots', async (t) => {
  const page = { data: [historyItem, threeItem], hasNext: false, totalElements: 2, totalPages: 1 };
  const signal = new AbortController().signal;
  t.mock.method(requestClient, 'request', async () => ({ data: page, status: 200 }));
  assert.deepEqual(await listSimulationHistory(0, 20, signal), page);
  const [a, b] = threeItem.loads;
  for (const invalid of [
    { ...historyItem, loads: [a, b] },
    { ...threeItem, loadFactor: 1 },
    { ...threeItem, caseId: 'unknown' },
    { ...threeItem, loads: [a, a] },
    { ...threeItem, loads: [a, { ...b, pMw: 2.01 }] },
    { ...threeItem, loads: [a, { ...b, qMvar: -1 }] },
    { ...threeItem, loads: [a, { ...b, pMw: '1' }] },
  ]) {
    page.data[1] = invalid;
    assert.deepEqual(await listSimulationHistory(0, 20, signal), { error: 'failed' });
  }
});

test('checks three-bus details by ID and preserves safe failures', async (t) => {
  const result = {
    caseId: threeItem.caseId,
    runId: threeItem.runId,
    converged: true,
    loads: [...threeItem.loads].reverse(),
    buses: ['BUS-A', 'BUS-B', 'BUS-SLACK'].map((id) => ({ id, voltagePu: 1 })),
    lines: ['LINE-2', 'LINE-1'].map((id) => ({ id, loadingPercent: 20 })),
  };
  let data = { ...threeItem, result };
  const read = () => getSimulationHistoryDetail(threeItem.runId, new AbortController().signal);
  t.mock.method(requestClient, 'request', async () => ({ data, status: 200 }));
  assert.deepEqual(await read(), data);
  for (const change of [
    { lines: result.lines.slice(1) },
    { buses: result.buses.slice(1) },
    { loads: threeItem.loads.map((load) => ({ ...load, pMw: 1 })) },
    { runId: historyItem.runId },
    { loadFactor: 1 },
  ]) {
    data = { ...threeItem, result: { ...result, ...change } };
    assert.deepEqual(await read(), { error: 'failed' });
  }
  data = { ...threeItem, status: 'SIMULATION_TIMEOUT', errorCode: 'SIMULATION_TIMEOUT' };
  assert.deepEqual(await read(), data);
  data = { ...data, result };
  assert.deepEqual(await read(), { error: 'failed' });
});
