<script setup lang="ts">
import type {
  SimulationHistoryDetail,
  SimulationHistoryError,
  SimulationHistoryItem,
  SimulationHistoryPage,
} from '#/types/simulation';

import { nextTick, onScopeDispose, ref, watch } from 'vue';

import { Alert, Button, Card, Tag } from 'antdv-next';

import {
  getSimulationHistoryDetail,
  listSimulationHistory,
} from '#/api/console/simulation';

const props = defineProps<{ refreshVersion: number }>();

const pageSize = 20;
const statuses: Record<SimulationHistoryItem['status'], string> = {
  INVALID_INPUT: '输入参数错误',
  NOT_CONVERGED: '仿真未收敛',
  PAYLOAD_TOO_LARGE: '请求过大',
  SIMULATION_BAD_RESPONSE: '仿真响应无效',
  SIMULATION_TIMEOUT: '仿真请求超时',
  SIMULATION_UNAVAILABLE: '仿真服务不可用',
  SUCCESS: '成功',
  UNKNOWN_CASE: '算例不可用',
  UNSUPPORTED_MEDIA_TYPE: '请求格式不受支持',
};

const errors: Record<SimulationHistoryError, string> = {
  failed: '读取历史记录失败，请重试。',
  forbidden: '当前账号没有查看仿真历史的权限。',
  invalidInput: '历史查询参数有误。',
  loginRequired: '登录已失效，请重新登录后查看仿真历史。',
  notFound: '历史记录不存在。',
  timeout: '历史查询超时，请重试。',
};

const page = ref(0);
const history = ref<SimulationHistoryPage>();
const listLoading = ref(false);
const listError = ref<SimulationHistoryError>();
const selected = ref<SimulationHistoryItem>();
const detail = ref<SimulationHistoryDetail>();
const detailLoading = ref(false);
const detailError = ref<SimulationHistoryError>();
const detailSection = ref<HTMLElement>();
let listRequest: AbortController | undefined;
let detailRequest: AbortController | undefined;
let detailTrigger: HTMLElement | undefined;

function closeDetail() {
  detailRequest?.abort();
  selected.value = undefined;
  detail.value = undefined;
  detailError.value = undefined;
  detailLoading.value = false;
}

function dismissDetail() {
  closeDetail();
  detailTrigger?.focus();
  detailTrigger = undefined;
}

async function loadPage(index: number) {
  listRequest?.abort();
  closeDetail();
  detailTrigger = undefined;
  const controller = new AbortController();
  listRequest = controller;
  page.value = index;
  listLoading.value = true;
  listError.value = undefined;
  history.value = undefined;

  const response = await listSimulationHistory(index, pageSize, controller.signal);
  if (controller.signal.aborted) return;
  if ('error' in response) {
    listError.value = response.error;
  } else {
    history.value = response;
  }
  listLoading.value = false;
}

async function openDetail(item: SimulationHistoryItem, event?: MouseEvent) {
  closeDetail();
  if (event?.currentTarget instanceof HTMLElement) {
    detailTrigger = event.currentTarget;
  }
  const controller = new AbortController();
  detailRequest = controller;
  selected.value = item;
  detailLoading.value = true;
  void nextTick(() => {
    if (!controller.signal.aborted) detailSection.value?.focus();
  });

  const response = await getSimulationHistoryDetail(item.runId, controller.signal);
  if (controller.signal.aborted) return;
  if ('error' in response) {
    detailError.value = response.error;
  } else {
    detail.value = response;
  }
  detailLoading.value = false;
}

function retryDetail() {
  if (selected.value) void openDetail(selected.value);
}

function loadLastPage() {
  if (history.value?.hasNext) void loadPage(history.value.totalPages - 1);
}

function formatTime(value: string) {
  return value.replace('T', ' ').slice(0, -1);
}

watch(() => props.refreshVersion, () => void loadPage(0), { immediate: true });
onScopeDispose(() => {
  listRequest?.abort();
  detailRequest?.abort();
});
</script>

<template>
  <Card title="仿真历史">
    <template #extra>
      <Button :loading="listLoading" @click="loadPage(0)">刷新历史</Button>
    </template>

    <div aria-live="polite">
      <Alert v-if="listLoading" message="正在加载仿真历史" type="info" show-icon />
      <div v-else-if="listError" class="history-actions">
        <Alert :message="errors[listError]" type="error" show-icon />
        <Button @click="loadPage(page)">重试列表</Button>
      </div>
      <template v-else-if="history">
        <p v-if="history.totalElements === 0">暂无仿真历史。</p>
        <template v-else>
          <p v-if="history.data.length === 0">当前页没有记录。</p>
          <table v-else aria-label="仿真历史列表">
            <thead>
              <tr>
                <th scope="col">受理时间（UTC）</th>
                <th scope="col">运行编号</th>
                <th scope="col">算例与负载</th>
                <th scope="col">状态</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="item in history.data" :key="item.runId">
                <td><time :datetime="item.createdAt">{{ formatTime(item.createdAt) }}</time></td>
                <td>
                  <Button
                    type="link"
                    :aria-label="`查看运行详情 ${item.runId}`"
                    :aria-expanded="selected?.runId === item.runId"
                    @click="openDetail(item, $event)"
                  >
                    {{ item.runId }}
                  </Button>
                </td>
                <td>
                  <template v-if="item.loads">三节点 · 双负载</template>
                  <template v-else>双节点 · {{ item.loadFactor }} 倍</template>
                </td>
                <td>
                  <Tag :color="item.status === 'SUCCESS' ? 'success' : 'error'">
                    {{ statuses[item.status] }}
                  </Tag>
                </td>
              </tr>
            </tbody>
          </table>
          <nav aria-label="仿真历史分页" class="history-actions pagination">
            <span>第 {{ page + 1 }} / {{ history.totalPages }} 页，共 {{ history.totalElements }} 条</span>
            <Button :disabled="page === 0" @click="loadPage(page - 1)">上一页</Button>
            <Button :disabled="!history.hasNext" @click="loadPage(page + 1)">下一页</Button>
            <Button :disabled="!history.hasNext" @click="loadLastPage">末页</Button>
          </nav>
        </template>
      </template>
    </div>

    <section
      v-if="selected"
      ref="detailSection"
      aria-label="运行详情"
      class="history-detail"
      tabindex="-1"
    >
      <div class="history-actions">
        <h2>运行详情</h2>
        <Button @click="dismissDetail">关闭详情</Button>
      </div>
      <div aria-live="polite">
        <Alert v-if="detailLoading" message="正在加载运行详情" type="info" show-icon />
        <div v-else-if="detailError" class="history-actions">
          <Alert :message="errors[detailError]" type="error" show-icon />
          <Button v-if="detailError !== 'notFound'" @click="retryDetail">重试详情</Button>
        </div>
        <template v-else-if="detail">
          <dl>
            <dt>运行编号</dt><dd>{{ detail.runId }}</dd>
            <dt>算例</dt><dd>{{ detail.caseId }}</dd>
            <template v-if="detail.loads">
              <template v-for="load in detail.loads" :key="load.busId">
                <dt>{{ load.busId }}</dt>
                <dd>P = {{ load.pMw }} MW，Q = {{ load.qMvar }} Mvar</dd>
              </template>
            </template>
            <template v-else>
              <dt>负载倍率</dt><dd>{{ detail.loadFactor }}</dd>
            </template>
            <dt>受理时间（UTC）</dt>
            <dd><time :datetime="detail.createdAt">{{ formatTime(detail.createdAt) }}</time></dd>
            <dt>状态</dt><dd>{{ statuses[detail.status] }}</dd>
            <template v-if="detail.errorCode">
              <dt>错误码</dt><dd><code>{{ detail.errorCode }}</code></dd>
            </template>
          </dl>
          <template v-if="detail.result">
            <table aria-label="历史节点电压">
              <thead><tr><th scope="col">节点</th><th scope="col">电压（p.u.）</th></tr></thead>
              <tbody>
                <tr v-for="bus in detail.result.buses" :key="bus.id">
                  <td>{{ bus.id }}</td><td>{{ bus.voltagePu.toFixed(6) }}</td>
                </tr>
              </tbody>
            </table>
            <table aria-label="历史线路负载率">
              <thead><tr><th scope="col">线路</th><th scope="col">负载率（%）</th></tr></thead>
              <tbody>
                <tr v-for="line in detail.result.lines" :key="line.id">
                  <td>{{ line.id }}</td><td>{{ line.loadingPercent.toFixed(4) }}</td>
                </tr>
              </tbody>
            </table>
          </template>
        </template>
      </div>
    </section>
  </Card>
</template>

<style scoped>
table {
  width: 100%;
  border-collapse: collapse;
}

th,
td {
  padding: 6px 8px;
  border-bottom: 1px solid hsl(var(--border));
  text-align: left;
  overflow-wrap: anywhere;
}

td :deep(button) {
  height: auto;
  padding: 0;
  white-space: normal;
  text-align: left;
}

.history-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.pagination,
.history-detail {
  margin-top: 16px;
}

.history-detail h2 {
  flex: 1;
  font-size: 16px;
  font-weight: 600;
}

.history-detail dl {
  display: grid;
  grid-template-columns: max-content minmax(0, 1fr);
  gap: 4px 12px;
  margin: 12px 0;
}

.history-detail dd {
  margin: 0;
  overflow-wrap: anywhere;
}
</style>
