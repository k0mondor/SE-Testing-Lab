import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { join } from 'node:path';

const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT_PACKAGE || 'playwright');
const accounts = JSON.parse(await readFile(process.env.ACCOUNTS_FILE, 'utf8'));
const base = process.env.U2_CONSOLE_URL;
let lastPage;
const pageLabel = (number) => new RegExp('第 ' + number + ' / ' + lastPage + ' 页');
const simulationPath = '/simulation/fixed-case';
const runPath = '/api/simulation/run';
const listPath = '/api/simulation/history';
const path = (response) => new URL(response.url()).pathname;
const browser = await chromium.launch({channel:'chrome'});
const page = await browser.newPage({ locale: 'zh-CN' });
page.setDefaultTimeout(65_000);

async function login(account) {
  await page.goto(base + '/auth/login');
  await page.locator('input[name=username]').fill(account.email);
  await page.locator('input[name=password]').fill(account.password);
  const response = page.waitForResponse((item) => path(item) === '/api/auth/user');
  await page.getByRole('button').filter({ hasText: '登录' }).click();
  const profile = await response;
  assert.equal(profile.status(), 200);
  assert.equal((await profile.json()).authority, account.authority);
}

async function logout() {
  await page.getByRole('button', { name: /仿真工程师/ }).click();
  await page.getByRole('menuitem', { name: /退出/ }).click();
  await page.getByRole('button', { name: /确\s*[认定]/ }).click();
  await page.waitForURL('**/auth/login');
}

const action = (name) => page.getByRole('button', { name, exact: true });
const table = page.getByRole('table', { name: '仿真历史列表' });
const lastButton = page.getByRole('button', { name: /^末\s*页$/ });
const detail = page.getByRole('region', { name: '运行详情' });
const openDetail = (runId) => action('查看运行详情 ' + runId).click();
const run = action('运行仿真');
const factorInput = page.getByRole('spinbutton', { name: '负载倍率' });
const listRows = () => table.getByRole('row').count().then((rows) => rows - 1);
let posted = 0;
page.on('request', (item) => { if (path(item) === runPath && item.method() === 'POST') posted++; });

async function successfulRun(factor, expectedVoltage, expectedLoading, doubleClick = false) {
  await factorInput.fill(String(factor));
  const resultResponse = page.waitForResponse((item) => path(item) === runPath);
  const latestList = page.waitForResponse((item) => path(item) === listPath);
  if (doubleClick) {
    await run.evaluate((button) => { button.click(); button.click(); });
  } else {
    await run.click();
  }
  const response = await resultResponse;
  assert.equal(response.status(), 200);
  assert.equal(response.request().postDataJSON().loadFactor, factor);
  const result = await response.json();
  await (await latestList).finished();
  await table.getByRole('button', { name: '查看运行详情 ' + result.runId }).waitFor();
  await page.getByText('本次倍率 ' + factor + ' · 基准倍率 1.0').waitFor();
  const voltageRow = page.getByRole('row', { name: /^BUS-LOAD / }).first();
  const loadingRow = page.getByRole('row', { name: /^LINE-1 / }).first();
  assert.equal(await voltageRow.getByRole('cell').last().innerText(), expectedVoltage);
  assert.equal(await loadingRow.getByRole('cell').last().innerText(), expectedLoading);
  return result;
}

const {execFileSync}=await import('node:child_process');
const docker=(...args)=>execFileSync('docker',args,{stdio:'pipe'});
page.setDefaultTimeout(30000);
try{
 await login(accounts.engineer);
 await page.getByRole('menuitem',{name:/固定电网仿真/}).click();
 await table.waitFor();
 let res;
 for(const p of [[0.5,'0.999600','15.0753',true],[1.5,'0.998798','45.2623'],[1.25,'0.998998','37.7110'],[.75,'0.999399','22.6175'],[1,'0.999199','30.1627'],[1,'0.999199','30.1627']]){
  res=await successfulRun(...p);console.log('PASS UI',...p,res.runId)
 }
 assert.equal(posted,6);
 await openDetail(res.runId);await detail.waitFor();console.log('PASS detail');
 try{
 docker('stop','-t','2','s2leadersim');
 const resp=page.waitForResponse(x=>path(x)===runPath);
 const list=page.waitForResponse(x=>path(x)===listPath);
 await run.click();
 const status=(await resp).status();console.log('outage HTTP',status);
 assert([503,504].includes(status));
 const first=(await (await list).json()).data[0];
 console.log('failure history',first.status,first.runId);
 assert(['SIMULATION_TIMEOUT','SIMULATION_UNAVAILABLE'].includes(first.status));
 await page.getByText(/仿真请求超时，请重试|仿真服务暂不可用，请稍后重试/).first().waitFor();
 await page.getByRole('row',{name:/^BUS-LOAD /}).first().waitFor({state:'hidden'});
 console.log('PASS cleared');
 await openDetail(first.runId);await detail.getByText(first.status,{exact:true}).first().waitFor();console.log('PASS failure detail')
 }finally{docker('start','s2leadersim')}
 for(let i=0;i<40;i++){if(docker('inspect','-f','{{.State.Health.Status}}','s2leadersim').toString().trim()==='healthy')break;await page.waitForTimeout(1000)}
 const retry=await successfulRun(1,'0.999199','30.1627');assert.notEqual(retry.runId,res.runId);console.log('PASS retry',retry.runId)
 for(const k of ['same','other']){
 await logout();await login(accounts[k]);await page.getByRole('menuitem',{name:/固定电网仿真/}).click();await table.waitFor();
 assert.equal(await table.getByText(retry.runId).count(),0);
 const code=await page.evaluate(async url=>(await fetch(url,{headers:{Authorization:'Bearer '+localStorage.getItem('jwt_token')}})).status,listPath+'/'+retry.runId);
 console.log(k,'no A row, separate detail probe HTTP',code)
 }
}finally{await browser.close()}
