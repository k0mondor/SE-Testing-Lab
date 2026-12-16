# DSH 会话导出 · 只读审查两处修复

- 任务 ID：`B1-PR10-R2-20261216`
- 主会话/子会话 ID：`723e9a1d-da44-4135-8f3b-2d9cd6fcdf5c`
- Agent 预设：`developer`
- 父会话：`session-c646ef19-09e2-4d4d-b6df-1a8632101c1c`
- 子角色标签：只读审查两处修复
- 模型：`deepseek-flash`；推理等级：`high`
- 工作目录：`/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab`
- 来源：DSH `session.v4.jsonl.zstd`。
- 导出范围：实际用户/父 Agent 消息、助手可见正文、工具调用参数和工具实际结果。
- 已排除：模型内部 reasoning/思考、传输握手、轮询/用量事件、系统提示和凭证。

## 用户 / 父 Agent 输入

你是 developer（developer），参与任务 B1-PR10-R2-20261216。工作目录是仓库根 /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab。只读审查：不改代码、不跑测试、不改任何文件、不 commit/push、不读密钥。

只读以下四个文件，不读无关文件：
- app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java
- app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java
- app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationClientTest.java
- app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java

审查 PR #10 第二轮两处修复是否存在阻断缺陷：
1) 请求总超时是否覆盖响应头及完整正文读取；延迟正文时是否及时取消并返回 HttpTimeoutException；控制器是否把该超时映射为 504（确认不是仅 header 超时、不是到点后才慢读、取消/线程/资源无明显问题）。
2) 纯空白 caseId 是否返回 400 INVALID_INPUT；其他非空字符串（如 " two-bus-20kv-v1 "、"TWO-BUS-20KV-V1"、未知串）是否仍严格匹配/返回 404，未被 trim/宽松匹配误放行。
同时确认新增测试确实覆盖上述场景、断言合理。只报告阻断缺陷与必要的非阻断边界。

交付：审查结论（含关键行号）、是否发现阻断缺陷、未独立复跑范围。最终消息即交接正文，中文简洁（约 200 字内）。不要写文件。

Your final answer is delivered automatically if your parent is still online. Include the result and relevant evidence in that answer; the parent does not receive your full transcript, tool output, or reasoning. If your last action is a message to your parent, the completion notice omits your final answer; include the result and relevant evidence in that message.

## 用户 / 父 Agent 输入

<system-reminder>
The following information describes your current session:

Current working directory: "/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab".

Current DSH file policy: workspace-write. Any available operation enforced by the DSH file sandbox may modify files under the session workspace: "/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab". Some platform temporary areas may also be writable.

Approval prompts are disabled in this session: actions that require approval are rejected automatically — do not request sandbox escalation (do not set `sandbox_permissions`).

You are a subagent delegated by agent "lead".
Your name is "developer".
The root agent of your collaboration tree is "lead".

To message other agents, use send_message({ agent: "<agent-name>", message: "..." }).
Use list_agents({}) to find your collaborator agents and their names.

You are a delegated subagent: your permission scope was fixed when you were started and cannot be widened from inside this session — operations that require approval are rejected automatically. When the task needs access beyond that scope, do not retry the denied operation; state the limitation in your reply so the delegating agent can handle it.

Current DeepSeek Harness implementation checkout: "/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/agent-team/.runtime/".

Current DeepSeek Harness Web GUI URL: "http://127.0.0.1:3080".
</system-reminder>

## 用户 / 父 Agent 输入

Time sampled while preparing turn 1, step 1: 2026-12-16T10:38:23+08:00[Asia/Shanghai]
Browser time zone for this request: unavailable. Ask the user to clarify otherwise-unqualified dates and times.
Elapsed since the preceding model-visible message: unavailable.

## 工具调用 · `read`

调用 ID：`call_00_ET_YdCNzTuALWR64p6lTeJd4622`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java"
}
```

## 工具调用 · `read`

调用 ID：`call_01_ET_yjEriZUpxUdtqhePTYLG7708`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java"
}
```

## 工具调用 · `read`

调用 ID：`call_02_ET_bJy6lLhcu8BUz8vj4cRz2014`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationClientTest.java"
}
```

## 工具调用 · `read`

调用 ID：`call_03_ET_nNtLqdI9xCHySKN5Nwc67745`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java"
}
```

### 实际结果 · `read` · `call_00_ET_YdCNzTuALWR64p6lTeJd4622`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.service.simulation;
2: 
3: import java.io.IOException;
4: import java.net.URI;
5: import java.net.http.HttpClient;
6: import java.net.http.HttpRequest;
7: import java.net.http.HttpResponse;
8: import java.net.http.HttpTimeoutException;
9: import java.time.Duration;
10: import java.util.concurrent.CompletableFuture;
11: import java.util.concurrent.ExecutionException;
12: import java.util.concurrent.TimeUnit;
13: import java.util.concurrent.TimeoutException;
14: 
15: /** The endpoint comes from service configuration. Callers supply validated JSON. */
16: public final class SimulationClient {
17:     public record Response(int statusCode, String body) {
18:     }
19: 
20:     public static final class UnavailableException extends IOException {
21:         public UnavailableException() {
22:             super("Simulation service unavailable");
23:         }
24:     }
25: 
26:     private final HttpClient client;
27:     private final URI endpoint;
28:     private final Duration requestTimeout;
29: 
30:     public SimulationClient(URI endpoint, Duration connectTimeout, Duration requestTimeout) {
31:         this.client = HttpClient.newBuilder().connectTimeout(connectTimeout).build();
32:         this.endpoint = endpoint;
33:         this.requestTimeout = requestTimeout;
34:     }
35: 
36:     public Response run(String json) throws IOException, InterruptedException {
37:         HttpRequest request = HttpRequest.newBuilder(endpoint)
38:                 .timeout(requestTimeout)
39:                 .header("Content-Type", "application/json")
40:                 .header("Accept", "application/json")
41:                 .POST(HttpRequest.BodyPublishers.ofString(json))
42:                 .build();
43:         CompletableFuture<HttpResponse<String>> pending =
44:                 client.sendAsync(request, HttpResponse.BodyHandlers.ofString());
45:         HttpResponse<String> response;
46:         try {
47:             response = pending.get(requestTimeout.toNanos(), TimeUnit.NANOSECONDS);
48:         } catch (TimeoutException e) {
49:             pending.cancel(true);
50:             throw new HttpTimeoutException("Simulation service timed out");
51:         } catch (InterruptedException e) {
52:             pending.cancel(true);
53:             throw e;
54:         } catch (ExecutionException e) {
55:             if (e.getCause() instanceof HttpTimeoutException timeout) {
56:                 throw timeout;
57:             }
58:             throw new UnavailableException();
59:         }
60:         return new Response(response.statusCode(), response.body());
61:     }
62: }

(End of file - total 62 lines)
</content>
```

### 实际结果 · `read` · `call_01_ET_yjEriZUpxUdtqhePTYLG7708`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.fasterxml.jackson.core.JsonParser;
4: import com.fasterxml.jackson.databind.JsonNode;
5: import com.fasterxml.jackson.databind.ObjectMapper;
6: import com.sconnect.server.service.simulation.SimulationClient;
7: import org.slf4j.Logger;
8: import org.slf4j.LoggerFactory;
9: import org.springframework.beans.factory.annotation.Value;
10: import org.springframework.http.HttpHeaders;
11: import org.springframework.http.MediaType;
12: import org.springframework.http.ResponseEntity;
13: import org.springframework.security.access.prepost.PreAuthorize;
14: import org.springframework.web.bind.annotation.PostMapping;
15: import org.springframework.web.bind.annotation.RequestBody;
16: import org.springframework.web.bind.annotation.RequestHeader;
17: import org.springframework.web.bind.annotation.RequestMapping;
18: import org.springframework.web.bind.annotation.RestController;
19: 
20: import java.io.IOException;
21: import java.net.URI;
22: import java.net.http.HttpTimeoutException;
23: import java.nio.charset.StandardCharsets;
24: import java.time.Duration;
25: import java.util.ArrayList;
26: import java.util.HashSet;
27: import java.util.List;
28: import java.util.Set;
29: import java.util.UUID;
30: 
31: @RestController
32: @RequestMapping("/api/simulation")
33: public class SimulationController {
34:     private static final Logger log = LoggerFactory.getLogger(SimulationController.class);
35:     private static final String CASE_ID = "two-bus-20kv-v1";
36:     private static final String INTERNAL_REQUEST = "{\"caseId\":\"" + CASE_ID + "\"}";
37:     private static final int MAX_REQUEST_BYTES = 4096;
38:     private static final Set<String> BUS_IDS = Set.of("BUS-SLACK", "BUS-LOAD");
39:     private static final Set<String> LINE_IDS = Set.of("LINE-1");
40:     private static final Set<String> DOWNSTREAM_CODES = Set.of(
41:             "INVALID_INPUT", "UNKNOWN_CASE", "PAYLOAD_TOO_LARGE", "UNSUPPORTED_MEDIA_TYPE",
42:             "NOT_CONVERGED", "INTERNAL_ERROR");
43: 
44:     private static final ErrorSpec INVALID_INPUT = new ErrorSpec(400, "INVALID_INPUT", "输入参数错误");
45:     private static final ErrorSpec UNKNOWN_CASE = new ErrorSpec(404, "UNKNOWN_CASE", "算例不存在");
46:     private static final ErrorSpec PAYLOAD_TOO_LARGE = new ErrorSpec(413, "PAYLOAD_TOO_LARGE", "请求体过大");
47:     private static final ErrorSpec UNSUPPORTED_MEDIA_TYPE =
48:             new ErrorSpec(415, "UNSUPPORTED_MEDIA_TYPE", "请求格式错误");
49:     private static final ErrorSpec NOT_CONVERGED = new ErrorSpec(422, "NOT_CONVERGED", "仿真未收敛");
50:     private static final ErrorSpec SIMULATION_BAD_RESPONSE =
51:             new ErrorSpec(502, "SIMULATION_BAD_RESPONSE", "仿真计算失败");
52:     private static final ErrorSpec SIMULATION_UNAVAILABLE =
53:             new ErrorSpec(503, "SIMULATION_UNAVAILABLE", "仿真服务不可用");
54:     private static final ErrorSpec SIMULATION_TIMEOUT =
55:             new ErrorSpec(504, "SIMULATION_TIMEOUT", "请求超时");
56: 
57:     public record RunResponse(UUID runId, String caseId, boolean converged,
58:                               List<BusResult> buses, List<LineResult> lines) {
59:     }
60: 
61:     public record BusResult(String id, double voltagePu) {
62:     }
63: 
64:     public record LineResult(String id, double loadingPercent) {
65:     }
66: 
67:     public record ErrorResponse(ErrorDetail error) {
68:     }
69: 
70:     public record ErrorDetail(String code, String message) {
71:     }
72: 
73:     private record ErrorSpec(int status, String code, String message) {
74:     }
75: 
76:     private final SimulationClient client;
77:     private final ObjectMapper mapper;
78: 
79:     public SimulationController(ObjectMapper mapper,
80:             @Value("${simulation.endpoint:http://simulation:8080/simulate}") URI endpoint,
81:             @Value("${simulation.connect-timeout-ms:2000}") int connectMs,
82:             @Value("${simulation.request-timeout-ms:5000}") int requestMs) {
83:         this.mapper = mapper;
84:         this.client = new SimulationClient(endpoint, Duration.ofMillis(connectMs), Duration.ofMillis(requestMs));
85:     }
86: 
87:     @PostMapping("/run")
88:     @PreAuthorize("hasAuthority('SIMULATION_ENGINEER') and principal.id != null and principal.tenantId != null and !principal.tenantId.isNullUid()")
89:     public ResponseEntity<?> run(
90:             @RequestHeader(value = HttpHeaders.CONTENT_TYPE, required = false) String contentType,
91:             @RequestBody(required = false) byte[] input) {
92:         if (!isJson(contentType)) {
93:             return error(UNSUPPORTED_MEDIA_TYPE);
94:         }
95:         return handle(input);
96:     }
97: 
98:     ResponseEntity<?> handle(byte[] input) {
99:         if (input == null || input.length == 0) {
100:             return error(INVALID_INPUT);
101:         }
102:         if (input.length > MAX_REQUEST_BYTES) {
103:             return error(PAYLOAD_TOO_LARGE);
104:         }
105: 
106:         JsonNode request = parseStrictJson(input);
107:         if (request == null || !request.isObject() || request.size() != 1 || !request.has("caseId")) {
108:             return error(INVALID_INPUT);
109:         }
110:         JsonNode caseNode = request.get("caseId");
111:         if (!caseNode.isTextual() || caseNode.textValue().isBlank()) {
112:             return error(INVALID_INPUT);
113:         }
114:         if (!CASE_ID.equals(caseNode.textValue())) {
115:             return error(UNKNOWN_CASE);
116:         }
117: 
118:         UUID runId = UUID.randomUUID();
119:         logAccepted(runId);
120:         try {
121:             SimulationClient.Response response = client.run(INTERNAL_REQUEST);
122:             ResponseEntity<?> result = mapResponse(response, runId);
123:             logCompleted(runId, result);
124:             return result;
125:         } catch (HttpTimeoutException e) {
126:             return error(SIMULATION_TIMEOUT);
127:         } catch (InterruptedException e) {
128:             Thread.currentThread().interrupt();
129:             return error(SIMULATION_UNAVAILABLE);
130:         } catch (IOException e) {
131:             return error(SIMULATION_UNAVAILABLE);
132:         } catch (RuntimeException e) {
133:             return error(SIMULATION_BAD_RESPONSE);
134:         }
135:     }
136: 
137:     private ResponseEntity<?> mapResponse(SimulationClient.Response response, UUID runId) {
138:         int status = response.statusCode();
139:         if (status == 200) {
140:             return success(response.body(), runId);
141:         }
142:         if (status == 503) {
143:             return error(SIMULATION_UNAVAILABLE);
144:         }
145:         if (status == 500) {
146:             return error(SIMULATION_BAD_RESPONSE);
147:         }
148: 
149:         String code = controlledDownstreamCode(response.body());
150:         if (status == 400 && "INVALID_INPUT".equals(code)) {
151:             return error(INVALID_INPUT);
152:         }
153:         if (status == 404 && "UNKNOWN_CASE".equals(code)) {
154:             return error(UNKNOWN_CASE);
155:         }
156:         if (status == 413 && "PAYLOAD_TOO_LARGE".equals(code)) {
157:             return error(PAYLOAD_TOO_LARGE);
158:         }
159:         if (status == 415 && "UNSUPPORTED_MEDIA_TYPE".equals(code)) {
160:             return error(UNSUPPORTED_MEDIA_TYPE);
161:         }
162:         if (status == 422 && "NOT_CONVERGED".equals(code)) {
163:             return error(NOT_CONVERGED);
164:         }
165:         return error(SIMULATION_BAD_RESPONSE);
166:     }
167: 
168:     private ResponseEntity<?> success(String body, UUID runId) {
169:         JsonNode result = parseStrictJson(body.getBytes(StandardCharsets.UTF_8));
170:         if (!hasExactFields(result, "caseId", "converged", "buses", "lines")
171:                 || !CASE_ID.equals(result.path("caseId").textValue())
172:                 || !result.path("converged").isBoolean()
173:                 || !result.path("converged").booleanValue()) {
174:             return error(SIMULATION_BAD_RESPONSE);
175:         }
176:         List<BusResult> buses = buses(result.get("buses"));
177:         List<LineResult> lines = lines(result.get("lines"));
178:         if (buses == null || lines == null) {
179:             return error(SIMULATION_BAD_RESPONSE);
180:         }
181:         return ResponseEntity.ok(new RunResponse(runId, CASE_ID, true, buses, lines));
182:     }
183: 
184:     private List<BusResult> buses(JsonNode records) {
185:         if (!records.isArray() || records.size() != BUS_IDS.size()) {
186:             return null;
187:         }
188:         List<BusResult> buses = new ArrayList<>(records.size());
189:         Set<String> ids = new HashSet<>();
190:         for (JsonNode record : records) {
191:             if (!hasExactFields(record, "id", "voltagePu") || !record.get("id").isTextual()) {
192:                 return null;
193:             }
194:             String id = record.get("id").textValue();
195:             Double value = finiteNumber(record.get("voltagePu"));
196:             if (!BUS_IDS.contains(id) || !ids.add(id) || value == null) {
197:                 return null;
198:             }
199:             buses.add(new BusResult(id, value));
200:         }
201:         return ids.equals(BUS_IDS) ? buses : null;
202:     }
203: 
204:     private List<LineResult> lines(JsonNode records) {
205:         if (!records.isArray() || records.size() != LINE_IDS.size()) {
206:             return null;
207:         }
208:         List<LineResult> lines = new ArrayList<>(records.size());
209:         Set<String> ids = new HashSet<>();
210:         for (JsonNode record : records) {
211:             if (!hasExactFields(record, "id", "loadingPercent") || !record.get("id").isTextual()) {
212:                 return null;
213:             }
214:             String id = record.get("id").textValue();
215:             Double value = finiteNumber(record.get("loadingPercent"));
216:             if (!LINE_IDS.contains(id) || !ids.add(id) || value == null) {
217:                 return null;
218:             }
219:             lines.add(new LineResult(id, value));
220:         }
221:         return ids.equals(LINE_IDS) ? lines : null;
222:     }
223: 
224:     private boolean hasExactFields(JsonNode node, String... expected) {
225:         if (node == null || !node.isObject() || node.size() != expected.length) {
226:             return false;
227:         }
228:         for (String field : expected) {
229:             if (!node.has(field)) {
230:                 return false;
231:             }
232:         }
233:         return true;
234:     }
235: 
236:     private boolean isJson(String contentType) {
237:         if (contentType == null || contentType.isBlank()) {
238:             return false;
239:         }
240:         try {
241:             return MediaType.parseMediaType(contentType).equalsTypeAndSubtype(MediaType.APPLICATION_JSON);
242:         } catch (IllegalArgumentException e) {
243:             return false;
244:         }
245:     }
246: 
247:     private Double finiteNumber(JsonNode node) {
248:         if (node == null || !node.isNumber()) {
249:             return null;
250:         }
251:         double value = node.doubleValue();
252:         return Double.isFinite(value) ? value : null;
253:     }
254: 
255:     private String controlledDownstreamCode(String body) {
256:         if (body.length() > MAX_REQUEST_BYTES) {
257:             return null;
258:         }
259:         JsonNode root = parseStrictJson(body.getBytes(StandardCharsets.UTF_8));
260:         JsonNode code = root == null ? null : root.path("error").path("code");
261:         if (code == null || !code.isTextual() || !DOWNSTREAM_CODES.contains(code.textValue())) {
262:             return null;
263:         }
264:         return code.textValue();
265:     }
266: 
267:     private JsonNode parseStrictJson(byte[] input) {
268:         try (JsonParser parser = mapper.getFactory().createParser(input)) {
269:             parser.enable(JsonParser.Feature.STRICT_DUPLICATE_DETECTION);
270:             JsonNode node = mapper.readTree(parser);
271:             return node != null && parser.nextToken() == null ? node : null;
272:         } catch (IOException | RuntimeException e) {
273:             return null;
274:         }
275:     }
276: 
277:     private ResponseEntity<ErrorResponse> error(ErrorSpec error) {
278:         return ResponseEntity.status(error.status()).body(
279:                 new ErrorResponse(new ErrorDetail(error.code(), error.message())));
280:     }
281: 
282:     private void logAccepted(UUID runId) {
283:         log.info("Simulation run accepted: runId={}", runId);
284:     }
285: 
286:     private void logCompleted(UUID runId, ResponseEntity<?> response) {
287:         String code = response.getBody() instanceof ErrorResponse error ? error.error().code() : "OK";
288:         log.info("Simulation run completed: runId={}, status={}, code={}",
289:                 runId, response.getStatusCode().value(), code);
290:     }
291: }

(End of file - total 291 lines)
</content>
```

### 实际结果 · `read` · `call_02_ET_bJy6lLhcu8BUz8vj4cRz2014`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationClientTest.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.service.simulation;
2: 
3: import com.sun.net.httpserver.HttpServer;
4: import org.junit.jupiter.api.AfterEach;
5: import org.junit.jupiter.api.BeforeEach;
6: import org.junit.jupiter.api.Test;
7: 
8: import java.net.InetSocketAddress;
9: import java.net.ServerSocket;
10: import java.net.URI;
11: import java.net.http.HttpTimeoutException;
12: import java.nio.charset.StandardCharsets;
13: import java.time.Duration;
14: import java.util.concurrent.atomic.AtomicReference;
15: 
16: import static org.junit.jupiter.api.Assertions.*;
17: 
18: class SimulationClientTest {
19:     private final AtomicReference<String> receivedBody = new AtomicReference<>();
20:     private final AtomicReference<String> receivedContentType = new AtomicReference<>();
21:     private HttpServer server;
22:     private volatile int status;
23:     private volatile String body;
24:     private volatile long delayMs;
25: 
26:     @BeforeEach
27:     void setUp() throws Exception {
28:         server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
29:         server.createContext("/simulate", exchange -> {
30:             try (exchange) {
31:                 receivedBody.set(new String(exchange.getRequestBody().readAllBytes(), StandardCharsets.UTF_8));
32:                 receivedContentType.set(exchange.getRequestHeaders().getFirst("Content-Type"));
33:                 if (delayMs > 0) {
34:                     try {
35:                         Thread.sleep(delayMs);
36:                     } catch (InterruptedException e) {
37:                         Thread.currentThread().interrupt();
38:                         return;
39:                     }
40:                 }
41:                 byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
42:                 exchange.sendResponseHeaders(status, bytes.length);
43:                 exchange.getResponseBody().write(bytes);
44:             }
45:         });
46:         server.start();
47:         status = 200;
48:         body = "{\"ok\":true}";
49:         delayMs = 0;
50:     }
51: 
52:     @AfterEach
53:     void tearDown() {
54:         server.stop(0);
55:     }
56: 
57:     @Test
58:     void preservesEveryHttpStatusAndBodyInsteadOfCollapsingNon200Results() throws Exception {
59:         for (int statusCode : new int[]{200, 400, 404, 413, 415, 422, 500, 503}) {
60:             status = statusCode;
61:             body = "{\"marker\":" + statusCode + "}";
62:             var response = client(1000, 1000).run("{\"caseId\":\"two-bus-20kv-v1\"}");
63:             assertEquals(statusCode, response.statusCode());
64:             assertEquals(body, response.body());
65:         }
66:         assertEquals("{\"caseId\":\"two-bus-20kv-v1\"}", receivedBody.get());
67:         assertTrue(receivedContentType.get().startsWith("application/json"));
68:     }
69: 
70:     @Test
71:     void identifiesTimeoutSeparatelyFromOtherIoFailures() throws Exception {
72:         delayMs = 500;
73:         assertThrows(HttpTimeoutException.class, () -> client(1000, 100).run("{}"));
74: 
75:         delayMs = 0;
76:         int closedPort;
77:         try (ServerSocket socket = new ServerSocket(0)) {
78:             closedPort = socket.getLocalPort();
79:         }
80:         var unreachable = new SimulationClient(URI.create("http://127.0.0.1:" + closedPort + "/simulate"),
81:                 Duration.ofMillis(500), Duration.ofSeconds(1));
82:         assertThrows(SimulationClient.UnavailableException.class, () -> unreachable.run("{}"));
83:     }
84: 
85:     @Test
86:     void totalTimeoutIncludesTheWholeResponseBodyRead() throws Exception {
87:         byte[] result = "{\"caseId\":\"two-bus-20kv-v1\",\"converged\":true}".getBytes(StandardCharsets.UTF_8);
88:         server.createContext("/slow-body", exchange -> {
89:             try (exchange) {
90:                 exchange.getRequestBody().readAllBytes();
91:                 exchange.sendResponseHeaders(200, result.length);
92:                 var output = exchange.getResponseBody();
93:                 output.write(result, 0, 1);
94:                 output.flush();
95:                 try {
96:                     Thread.sleep(700);
97:                 } catch (InterruptedException e) {
98:                     Thread.currentThread().interrupt();
99:                     return;
100:                 }
101:                 output.write(result, 1, result.length - 1);
102:                 output.flush();
103:             }
104:         });
105:         var uri = URI.create("http://127.0.0.1:" + server.getAddress().getPort() + "/slow-body");
106:         var slowBodyClient = new SimulationClient(uri, Duration.ofMillis(1000), Duration.ofMillis(100));
107:         long started = System.nanoTime();
108:         assertThrows(HttpTimeoutException.class, () -> slowBodyClient.run("{}"));
109:         long elapsedMs = Duration.ofNanos(System.nanoTime() - started).toMillis();
110:         assertTrue(elapsedMs < 450, "request timeout waited for the delayed body: " + elapsedMs + " ms");
111:         System.out.println("PASS total response timeout returned in " + elapsedMs + " ms");
112:     }
113: 
114:     private SimulationClient client(int connectMs, int requestMs) {
115:         URI uri = URI.create("http://127.0.0.1:" + server.getAddress().getPort() + "/simulate");
116:         return new SimulationClient(uri, Duration.ofMillis(connectMs), Duration.ofMillis(requestMs));
117:     }
118: }

(End of file - total 118 lines)
</content>
```

### 实际结果 · `read` · `call_03_ET_nNtLqdI9xCHySKN5Nwc67745`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.fasterxml.jackson.databind.JsonNode;
4: import com.fasterxml.jackson.databind.ObjectMapper;
5: import com.sun.net.httpserver.HttpServer;
6: import org.junit.jupiter.api.AfterEach;
7: import org.junit.jupiter.api.BeforeEach;
8: import org.junit.jupiter.api.Test;
9: import org.springframework.aop.framework.ProxyFactory;
10: import org.springframework.http.MediaType;
11: import org.springframework.http.ResponseEntity;
12: import org.springframework.security.access.AccessDeniedException;
13: import org.springframework.security.authentication.TestingAuthenticationToken;
14: import org.springframework.security.authorization.method.AuthorizationManagerBeforeMethodInterceptor;
15: import org.springframework.security.core.context.SecurityContextHolder;
16: 
17: import java.net.InetSocketAddress;
18: import java.net.URI;
19: import java.nio.charset.StandardCharsets;
20: import java.util.List;
21: import java.util.UUID;
22: 
23: import static org.junit.jupiter.api.Assertions.*;
24: 
25: class SimulationControllerTest {
26:     private static final String CASE = "two-bus-20kv-v1";
27:     private static final String REQUEST = "{\"caseId\":\"" + CASE + "\"}";
28:     private static final String VALID = """
29:             {"caseId":"two-bus-20kv-v1","converged":true,
30:              "buses":[{"id":"BUS-LOAD","voltagePu":0.9991989968543008},
31:                       {"id":"BUS-SLACK","voltagePu":1.0}],
32:              "lines":[{"id":"LINE-1","loadingPercent":30.16272930776498}]}
33:             """;
34: 
35:     private final ObjectMapper mapper = new ObjectMapper();
36:     public record TestTenant(boolean nullUid) {
37:         public boolean isNullUid() {
38:             return nullUid;
39:         }
40:     }
41: 
42:     public record TestPrincipal(UUID id, TestTenant tenantId) {
43:     }
44: 
45:     private final TestPrincipal principal = new TestPrincipal(UUID.randomUUID(), new TestTenant(false));
46:     private HttpServer downstream;
47:     private SimulationController controller;
48:     private volatile String response;
49:     private volatile int calls;
50:     private volatile int status;
51:     private volatile long delayMs;
52:     private volatile long bodyDelayMs;
53: 
54:     @BeforeEach
55:     void setup() throws Exception {
56:         downstream = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
57:         downstream.createContext("/run", exchange -> {
58:             try (exchange) {
59:                 calls++;
60:                 if (delayMs > 0) {
61:                     try {
62:                         Thread.sleep(delayMs);
63:                     } catch (InterruptedException e) {
64:                         Thread.currentThread().interrupt();
65:                         return;
66:                     }
67:                 }
68:                 exchange.getRequestBody().readAllBytes();
69:                 byte[] bytes = response.getBytes(StandardCharsets.UTF_8);
70:                 exchange.sendResponseHeaders(status, bytes.length);
71:                 var output = exchange.getResponseBody();
72:                 if (bodyDelayMs > 0 && bytes.length > 0) {
73:                     output.write(bytes, 0, 1);
74:                     output.flush();
75:                     try {
76:                         Thread.sleep(bodyDelayMs);
77:                     } catch (InterruptedException e) {
78:                         Thread.currentThread().interrupt();
79:                         return;
80:                     }
81:                     output.write(bytes, 1, bytes.length - 1);
82:                 } else {
83:                     output.write(bytes);
84:                 }
85:                 output.flush();
86:             }
87:         });
88:         downstream.start();
89:         status = 200;
90:         response = VALID;
91:         bodyDelayMs = 0;
92:         controller = controllerFor(1000, 2000);
93:     }
94: 
95:     @AfterEach
96:     void stop() {
97:         Thread.interrupted();
98:         SecurityContextHolder.clearContext();
99:         downstream.stop(0);
100:     }
101: 
102:     private SimulationController controllerFor(int connectMs, int requestMs) {
103:         URI uri = URI.create("http://127.0.0.1:" + downstream.getAddress().getPort() + "/run");
104:         return new SimulationController(mapper, uri, connectMs, requestMs);
105:     }
106: 
107:     private ResponseEntity<?> run(String json) {
108:         return controller.handle(json.getBytes(StandardCharsets.UTF_8));
109:     }
110: 
111:     private JsonNode body(ResponseEntity<?> response) {
112:         return mapper.valueToTree(response.getBody());
113:     }
114: 
115:     private void assertError(ResponseEntity<?> actual, int expectedStatus, String expectedCode, String expectedMessage) {
116:         assertEquals(expectedStatus, actual.getStatusCode().value());
117:         JsonNode body = body(actual);
118:         assertEquals(1, body.size());
119:         assertTrue(body.has("error"));
120:         assertEquals(expectedCode, body.at("/error/code").asText());
121:         assertEquals(expectedMessage, body.at("/error/message").asText());
122:         String serialized = body.toString();
123:         assertFalse(serialized.contains("internal.invalid"));
124:         assertFalse(serialized.contains("secret-token"));
125:         assertFalse(serialized.contains("http://"));
126:     }
127: 
128:     private static String errorBody(String code) {
129:         return "{\"error\":{\"code\":\"" + code
130:                 + "\",\"message\":\"internal.invalid secret-token http://downstream\"}}";
131:     }
132: 
133:     @Test
134:     void methodSecurityDeniesOtherRolesAndInvalidTenantBeforeDispatch() {
135:         var factory = new ProxyFactory(controller);
136:         factory.setProxyTargetClass(true);
137:         factory.addAdvisor(AuthorizationManagerBeforeMethodInterceptor.preAuthorize());
138:         var secured = (SimulationController) factory.getProxy();
139:         byte[] request = REQUEST.getBytes(StandardCharsets.UTF_8);
140:         for (String role : new String[]{"CUSTOMER_USER", "SYS_ADMIN", "TENANT_ADMIN"}) {
141:             SecurityContextHolder.getContext().setAuthentication(new TestingAuthenticationToken(principal, null, role));
142:             assertThrows(AccessDeniedException.class,
143:                     () -> secured.run(MediaType.APPLICATION_JSON_VALUE, request));
144:         }
145:         var invalidTenant = new TestPrincipal(UUID.randomUUID(), new TestTenant(true));
146:         SecurityContextHolder.getContext().setAuthentication(
147:                 new TestingAuthenticationToken(invalidTenant, null, "SIMULATION_ENGINEER"));
148:         assertThrows(AccessDeniedException.class,
149:                 () -> secured.run(MediaType.APPLICATION_JSON_VALUE, request));
150:         assertEquals(0, calls);
151: 
152:         SecurityContextHolder.getContext().setAuthentication(
153:                 new TestingAuthenticationToken(principal, null, "SIMULATION_ENGINEER"));
154:         assertEquals(200, secured.run(MediaType.APPLICATION_JSON_VALUE, request).getStatusCode().value());
155:         assertEquals(1, calls);
156:     }
157: 
158:     @Test
159:     void fixedCaseReturnsOnlyTheConfirmedPublicShapeAndUniqueRunIds() {
160:         var first = controller.handle(REQUEST.getBytes(StandardCharsets.UTF_8));
161:         var second = controller.handle(REQUEST.getBytes(StandardCharsets.UTF_8));
162: 
163:         assertEquals(200, first.getStatusCode().value());
164:         JsonNode body = body(first);
165:         assertEquals(5, body.size());
166:         for (String field : List.of("runId", "caseId", "converged", "buses", "lines")) {
167:             assertTrue(body.has(field));
168:         }
169:         UUID firstRun = UUID.fromString(body.get("runId").asText());
170:         UUID secondRun = UUID.fromString(body(second).get("runId").asText());
171:         assertNotEquals(firstRun, secondRun);
172:         assertEquals(CASE, body.get("caseId").asText());
173:         assertTrue(body.get("converged").booleanValue());
174:         assertEquals(2, body.get("buses").size());
175:         assertEquals(1, body.get("lines").size());
176:         assertEquals(1.0, body.at("/buses/1/voltagePu").asDouble());
177:         assertEquals(30.16272930776498, body.at("/lines/0/loadingPercent").asDouble());
178:         assertFalse(body.has("diagnostics"));
179:         assertEquals(2, calls);
180:     }
181: 
182:     @Test
183:     void requestAcceptsOnlyTheExactKnownCaseObject() {
184:         for (String invalid : new String[]{
185:                 "", " ", "null", "[]", "1", "\"two-bus-20kv-v1\"", "{}",
186:                 "{\"caseId\":null}", "{\"caseId\":1}", "{\"caseId\":true}", "{\"caseId\":\"\"}",
187:                 "{\"caseId\":\"   \"}",
188:                 "{\"caseId\":\"" + CASE + "\",\"tenantId\":\"forged\"}",
189:                 "{\"caseId\":\"" + CASE + "\",\"userId\":\"forged\"}",
190:                 "{\"caseId\":\"" + CASE + "\",\"loadMultiplier\":1}",
191:                 "{\"caseId\":\"" + CASE + "\",\"caseId\":\"" + CASE + "\"}",
192:                 "{\"caseId\":\"" + CASE + "\"} {}",
193:                 "{\"caseId\":\"" + CASE + "\"}}" ,
194:                 "{\"caseId\":\"" + CASE + "\",}",
195:         }) {
196:             assertError(run(invalid), 400, "INVALID_INPUT", "输入参数错误");
197:         }
198:         assertError(controller.handle(null), 400, "INVALID_INPUT", "输入参数错误");
199:         assertError(controller.handle(new byte[]{(byte) 0xC3, (byte) 0x28}), 400, "INVALID_INPUT", "输入参数错误");
200:         assertError(run("{\"caseId\":\"missing\"}"), 404, "UNKNOWN_CASE", "算例不存在");
201:         assertError(run("{\"caseId\":\"TWO-BUS-20KV-V1\"}"), 404, "UNKNOWN_CASE", "算例不存在");
202:         assertError(run("{\"caseId\":\" " + CASE + "\"}"), 404, "UNKNOWN_CASE", "算例不存在");
203:         assertEquals(0, calls);
204:     }
205: 
206:     @Test
207:     void enforcesExactly4096RequestBytes() {
208:         byte[] canonical = REQUEST.getBytes(StandardCharsets.UTF_8);
209:         byte[] atLimit = new byte[4096];
210:         System.arraycopy(canonical, 0, atLimit, 0, canonical.length);
211:         java.util.Arrays.fill(atLimit, canonical.length, atLimit.length, (byte) ' ');
212:         assertEquals(200, controller.handle(atLimit).getStatusCode().value());
213:         assertEquals(1, calls);
214: 
215:         byte[] overLimit = java.util.Arrays.copyOf(atLimit, 4097);
216:         overLimit[4096] = ' ';
217:         assertError(controller.handle(overLimit), 413, "PAYLOAD_TOO_LARGE", "请求体过大");
218:         assertEquals(1, calls);
219:     }
220: 
221:     @Test
222:     void acceptsOnlyApplicationJsonMediaType() {
223:         byte[] request = REQUEST.getBytes(StandardCharsets.UTF_8);
224:         for (String contentType : new String[]{
225:                 null, "", "text/plain", "application/json-patch+json"
226:         }) {
227:             var actual = controller.run(contentType, request);
228:             assertEquals(415, actual.getStatusCode().value(), String.valueOf(contentType));
229:             assertError(actual, 415, "UNSUPPORTED_MEDIA_TYPE", "请求格式错误");
230:         }
231:         assertEquals(200, controller.run("application/json;charset=UTF-8", request).getStatusCode().value());
232:         assertEquals(1, calls);
233:     }
234: 
235:     @Test
236:     void mapsEveryConfirmedDownstreamBusinessStatusWithoutLeakingDiagnostics() {
237:         assertMapped(400, errorBody("INVALID_INPUT"), 400, "INVALID_INPUT", "输入参数错误");
238:         assertMapped(404, errorBody("UNKNOWN_CASE"), 404, "UNKNOWN_CASE", "算例不存在");
239:         assertMapped(413, errorBody("PAYLOAD_TOO_LARGE"), 413, "PAYLOAD_TOO_LARGE", "请求体过大");
240:         assertMapped(415, errorBody("UNSUPPORTED_MEDIA_TYPE"), 415, "UNSUPPORTED_MEDIA_TYPE", "请求格式错误");
241:         assertMapped(422, errorBody("NOT_CONVERGED"), 422, "NOT_CONVERGED", "仿真未收敛");
242:         assertMapped(500, errorBody("INTERNAL_ERROR"), 502, "SIMULATION_BAD_RESPONSE", "仿真计算失败");
243:         assertMapped(503, "{\"error\":{\"message\":\"http://internal.invalid secret-token\"}}",
244:                 503, "SIMULATION_UNAVAILABLE", "仿真服务不可用");
245: 
246:         for (var mismatch : new Object[][]{
247:                 {400, errorBody("UNKNOWN_CASE")},
248:                 {404, errorBody("INVALID_INPUT")},
249:                 {413, errorBody("INTERNAL_ERROR")},
250:                 {415, "{}"},
251:                 {422, errorBody("INTERNAL_ERROR")},
252:                 {400, "malformed"},
253:                 {201, VALID},
254:                 {418, errorBody("NOT_CONVERGED")},
255:         }) {
256:             assertMapped((int) mismatch[0], (String) mismatch[1],
257:                     502, "SIMULATION_BAD_RESPONSE", "仿真计算失败");
258:         }
259:     }
260: 
261:     private void assertMapped(int downstreamStatus, String downstreamBody,
262:                               int coreStatus, String code, String message) {
263:         status = downstreamStatus;
264:         response = downstreamBody;
265:         assertError(run(REQUEST), coreStatus, code, message);
266:     }
267: 
268:     @Test
269:     void rejectsEveryInvalidHttp200ShapeAsBadResponse() {
270:         List<String> invalid = List.of(
271:                 "", "null", "[]", "{}", "malformed", "{} {}",
272:                 VALID.replace("\"caseId\":\"two-bus-20kv-v1\"", "\"caseId\":\"other\""),
273:                 VALID.replace("\"converged\":true", "\"converged\":false"),
274:                 VALID.replace("\"converged\":true", "\"converged\":\"true\""),
275:                 VALID.replace("\"converged\":true", "\"converged\":1"),
276:                 VALID.replace("\"lines\":", "\"diagnostics\":\"secret-token\",\"lines\":"),
277:                 "{\"caseId\":\"two-bus-20kv-v1\",\"converged\":true,\"buses\":[],"
278:                         + "\"lines\":[{\"id\":\"LINE-1\",\"loadingPercent\":30.16272930776498}]}",
279:                 "{\"caseId\":\"two-bus-20kv-v1\",\"converged\":true,"
280:                         + "\"buses\":[{\"id\":\"BUS-SLACK\",\"voltagePu\":1.0}],"
281:                         + "\"lines\":[{\"id\":\"LINE-1\",\"loadingPercent\":30.16272930776498}]}",
282:                 VALID.replace("\"BUS-LOAD\"", "\"BUS-SLACK\""),
283:                 VALID.replace("\"BUS-LOAD\"", "\"BUS-EXTRA\""),
284:                 VALID.replace("\"voltagePu\":1.0", "\"voltagePu\":true"),
285:                 VALID.replace("\"voltagePu\":1.0", "\"voltagePu\":\"1.0\""),
286:                 VALID.replace("\"voltagePu\":1.0", "\"voltagePu\":null"),
287:                 VALID.replace("\"voltagePu\":1.0", "\"voltagePu\":1e400"),
288:                 VALID.replace("\"id\":\"LINE-1\"", "\"id\":\"LINE-2\""),
289:                 VALID.replace("\"loadingPercent\":30.16272930776498", "\"loadingPercent\":true"),
290:                 VALID.replace("\"loadingPercent\":30.16272930776498", "\"loadingPercent\":\"30\""),
291:                 VALID.replace("\"lines\":[{\"id\":\"LINE-1\",\"loadingPercent\":30.16272930776498}]", "\"lines\":[]"),
292:                 VALID.replace("\"lines\":[{\"id\":\"LINE-1\",\"loadingPercent\":30.16272930776498}]",
293:                         "\"lines\":[{\"id\":\"LINE-1\",\"loadingPercent\":30.16},{\"id\":\"LINE-1\",\"loadingPercent\":30.16}]")
294:         );
295:         for (String invalidResponse : invalid) {
296:             status = 200;
297:             response = invalidResponse;
298:             var actual = run(REQUEST);
299:             assertEquals(502, actual.getStatusCode().value(), invalidResponse);
300:             assertError(actual, 502, "SIMULATION_BAD_RESPONSE", "仿真计算失败");
301:             JsonNode body = body(actual);
302:             assertFalse(body.has("runId"));
303:             assertFalse(body.has("buses"));
304:             assertFalse(body.has("lines"));
305:         }
306:     }
307: 
308:     @Test
309:     void requestTimeoutMapsTo504AndInterruptedRequestRestoresTheInterruptFlag() {
310:         delayMs = 500;
311:         var timedOut = controllerFor(1000, 100).handle(REQUEST.getBytes(StandardCharsets.UTF_8));
312:         assertError(timedOut, 504, "SIMULATION_TIMEOUT", "请求超时");
313: 
314:         delayMs = 0;
315:         Thread.currentThread().interrupt();
316:         var interrupted = controller.handle(REQUEST.getBytes(StandardCharsets.UTF_8));
317:         assertError(interrupted, 503, "SIMULATION_UNAVAILABLE", "仿真服务不可用");
318:         assertTrue(Thread.currentThread().isInterrupted());
319:         Thread.interrupted();
320:     }
321: 
322:     @Test
323:     void delayedResponseBodyStillHonorsTheTotalRequestTimeout() {
324:         bodyDelayMs = 500;
325:         long started = System.nanoTime();
326:         var actual = controllerFor(1000, 100).handle(REQUEST.getBytes(StandardCharsets.UTF_8));
327:         long elapsedMs = java.time.Duration.ofNanos(System.nanoTime() - started).toMillis();
328:         assertTrue(elapsedMs < 450, "controller waited for the delayed body: " + elapsedMs + " ms");
329:         System.out.println("PASS total response timeout returned in " + elapsedMs + " ms");
330:         assertError(actual, 504, "SIMULATION_TIMEOUT", "请求超时");
331:     }
332: }

(End of file - total 332 lines)
</content>
```

## 助手可见结论

未发现阻断缺陷。Client L37-50：请求自身设置的 `timeout` 只覆盖响应头；`pending.get` 的总时限也覆盖正文读取。超时后先调用 `cancel(true)`，再抛出 `HttpTimeoutException`；Controller L125-126 将该异常映射为 504。ClientTest L86-112 与 ControllerTest L322-331 断言请求在 100ms 时限内返回（<450ms）且返回 504；纯空白 caseId 在 Controller L111 经 `isBlank` 返回 400，其他非空字符串在 L114 经 `equals` 精确匹配后返回 404。测试 L200-202 覆盖了带前导空格、大写和未知字符串。非阻断：尾随空格未列入测试；NBSP 不会被 `isBlank` 判为空白，因此会返回 404；连接超时也映射为 504，但未测试；未断言下游连接是否实际断开。未运行测试或编译，仅只读四文件。
