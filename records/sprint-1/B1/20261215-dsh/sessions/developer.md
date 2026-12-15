# DSH 会话导出 · 后端实现只读缺陷审查

- 任务 ID：`B1-DSH-20261215`
- 主会话/子会话 ID：`44ff35b1-703d-42fd-9e4d-b77091dbc0c7`
- Agent 预设：`developer`
- 父会话：`session-9f7ef287-5d8a-4955-b7df-569872bd36d0`
- 子角色标签：后端实现只读缺陷审查
- 模型：`deepseek-flash`；推理等级：`high`
- 工作目录：`/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab`
- 来源：DSH `session.v4.jsonl.zstd`。
- 导出范围：实际用户/父 Agent 消息、助手可见正文、工具调用参数和工具实际结果。
- 已排除：模型内部 reasoning/思考、传输握手、轮询/用量事件、系统提示和凭证。

## 用户 / 父 Agent 输入

任务ID：B1-DSH-20261215（Sprint 1 后端补齐的实现后独立审计/回归，不重做实现）。你是 developer 角色，只读审查，不修改源码/测试/文档/配置，不跑测试，不重复测试，不读密钥。

请只读审查当前未提交差异涉及的后端实现与相关测试，重点：
- 角色分配/登录：AuthController、UserController、Authority、UserDataValidator、UserServiceImpl，以及 application 测试 UserRoleAssignmentTest、SimulationJwtTest、SimulationEngineerValidatorTest（含 dao 下新增测试）和 webconsole 中 authority.ts/auth.ts 的对应改动是否一致。
- 租户边界：角色/租户校验、数据校验与登录/分配流程是否越权或漏校验。
- 运行接口：SimulationController.java、SimulationClient.java 的参数校验、租户/权限、超时、错误处理、下游调用。
- 相关测试是否真正覆盖上述行为（只看，不运行）。
查看差异用：`env GIT_CONFIG_COUNT=0 git status --short`、`env GIT_CONFIG_COUNT=0 git diff -- <path>`；未跟踪文件直接只读。可按需读 docs/team-plan/03-backend.md 与 docs/backend-sprint1.md 对照，但不要重复 requirements 的长篇文档映射。

输出（中文、简洁）：
1. 具体缺陷清单（若有）：每次给严重级别、文件:行号、触发条件、影响、建议修复方向；若无则明确写「未发现阻断性缺陷」。
2. 非阻断问题/风险与未验证范围（例如需要真实环境或独立测试才能确认的点）。
3. 说明你未改文件、未跑测试。
最终回复即交给项目经理的交接正文。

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

Time sampled while preparing turn 1, step 1: 2026-12-15T17:26:17+08:00[Asia/Shanghai]
Browser time zone for this request: unavailable. Ask the user to clarify otherwise-unqualified dates and times.
Elapsed since the preceding model-visible message: unavailable.

## 工具调用 · `bash`

调用 ID：`call_00_p9Gw5maLgcvbzpVxXwQr0837`

```text
{
  "description": "Show uncommitted changes status",
  "command": "env GIT_CONFIG_COUNT=0 git status --short"
}
```

### 实际结果 · `bash` · `call_00_p9Gw5maLgcvbzpVxXwQr0837`

```text
 M app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java
 M app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java
 M app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java
 M app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java
 M app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java
 M app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java
 M app/deliverable/webconsole/src/apps/console/src/enums/authority.ts
 M app/deliverable/webconsole/src/apps/console/src/store/auth.ts
 M app/script/test/README.md
 M app/script/test/run.sh
?? app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/UserRoleAssignmentTest.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/
?? docs/backend-sprint1.md
?? records/sprint-1/B1/
```

## 工具调用 · `bash`

调用 ID：`call_00_1tBJq9Bl4YnubMpR1mFe7227`

```text
{
  "description": "Show diffs of backend Java files",
  "command": "env GIT_CONFIG_COUNT=0 git diff -- app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java"
}
```

### 实际结果 · `bash` · `call_00_1tBJq9Bl4YnubMpR1mFe7227`

```text
diff --git a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java
index 8357d95..50dfeab 100644
--- a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java
+++ b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java
@@ -73,7 +73,7 @@ public class AuthController extends BaseController {
 
     @ApiOperation(value = "Get current User (getUser)",
             notes = "Get the information about the User which credentials are used to perform this REST API call.")
-    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
+    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER', 'SIMULATION_ENGINEER')")
     @GetMapping(value = "/auth/user")
     public User getUser() throws SconnectException {
         SecurityUser securityUser = getCurrentUser();
@@ -84,7 +84,7 @@ public class AuthController extends BaseController {
 
     @ApiOperation(value = "Logout (logout)",
             notes = "Special API call to record the 'logout' of the user to the Audit Logs. Since platform uses [JWT](https://jwt.io/), the actual logout is the procedure of clearing the [JWT](https://jwt.io/) token on the client side. ")
-    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
+    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER', 'SIMULATION_ENGINEER')")
     @PostMapping(value = "/auth/logout")
     public void logout(HttpServletRequest request) throws SconnectException {
         logLogoutAction(request);
diff --git a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java
index 03c6d14..af346df 100644
--- a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java
+++ b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java
@@ -219,6 +219,12 @@ public class UserController extends BaseController {
             @Parameter(description = "A list of entity group ids, separated by comma ','", array = @ArraySchema(schema = @Schema(type = "string")))
             @RequestParam(name = "entityGroupIds", required = false) String[] strEntityGroupIds,
             HttpServletRequest request) throws SconnectException {
+        if (user.getAuthority() == Authority.SIMULATION_ENGINEER &&
+                (getCurrentUser().getAuthority() != Authority.TENANT_ADMIN ||
+                 (user.getTenantId() != null && !user.getTenantId().equals(getCurrentUser().getTenantId())))) {
+            throw new SconnectException("Only the owning tenant administrator can manage simulation engineers",
+                    SconnectErrorCode.PERMISSION_DENIED);
+        }
         if (!Authority.SYS_ADMIN.equals(getCurrentUser().getAuthority())) {
             user.setTenantId(getCurrentUser().getTenantId());
         }
diff --git a/app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java b/app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java
index 5e743a5..bdb7ac7 100644
--- a/app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java
+++ b/app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java
@@ -7,6 +7,7 @@ public enum Authority {
     SYS_ADMIN(0),
     TENANT_ADMIN(1),
     CUSTOMER_USER(2),
+    SIMULATION_ENGINEER(3),
 
     REFRESH_TOKEN(10),
     PRE_VERIFICATION_TOKEN(11),
diff --git a/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java b/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java
index 03b8b66..827358f 100644
--- a/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java
+++ b/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java
@@ -93,6 +93,11 @@ public class UserDataValidator extends DataValidator<User> {
                     throw new DataValidationException("System administrator can't be assigned neither to tenant nor to customer!");
                 }
                 break;
+            case SIMULATION_ENGINEER:
+                if (tenantId.isNullUid() || !customerId.isNullUid() || !tenantId.equals(requestTenantId)) {
+                    throw new DataValidationException("Simulation engineer requires the current tenant and no customer!");
+                }
+                break;
             case TENANT_ADMIN:
                 if (tenantId.getId().equals(ModelConstants.NULL_UUID)) {
                     throw new DataValidationException("Tenant administrator should be assigned to tenant!");
diff --git a/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java b/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java
index 4b52d10..06b57c2 100644
--- a/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java
+++ b/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java
@@ -222,7 +222,8 @@ public class UserServiceImpl extends AbstractCachedEntityService<UserCacheKey, U
         log.trace("Executing saveUser [{}]", user);
         User oldUser = null;
         if (doValidate) {
-            oldUser = userValidator.validate(user, User::getTenantId);
+            oldUser = userValidator.validate(user, candidate -> candidate.getAuthority() == Authority.SIMULATION_ENGINEER
+                    ? tenantId : candidate.getTenantId());
         } else if (user.getId() != null) {
             oldUser = findUserById(tenantId, user.getId());
         }
```

## 工具调用 · `bash`

调用 ID：`call_01_BhMOjI1uIGF5m6PoMcbK5230`

```text
{
  "description": "Show diffs of simulation client and webconsole",
  "command": "env GIT_CONFIG_COUNT=0 git diff -- app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java app/deliverable/webconsole/src/apps/console/src/enums/authority.ts app/deliverable/webconsole/src/apps/console/src/store/auth.ts"
}
```

### 实际结果 · `bash` · `call_01_BhMOjI1uIGF5m6PoMcbK5230`

```text
diff --git a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java
index f85da6d..6cfdf72 100644
--- a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java
+++ b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java
@@ -10,6 +10,12 @@ import java.time.Duration;
 
 /** The endpoint comes from service configuration. Callers supply validated JSON. */
 public final class SimulationClient {
+    public static final class NotConvergedException extends IOException {
+        public NotConvergedException() {
+            super("Simulation did not converge");
+        }
+    }
+
     private final HttpClient client;
     private final URI endpoint;
     private final Duration requestTimeout;
@@ -35,6 +41,9 @@ public final class SimulationClient {
         } catch (IOException e) {
             throw new IOException("Simulation service unavailable");
         }
+        if (response.statusCode() == 422) {
+            throw new NotConvergedException();
+        }
         if (response.statusCode() != 200) {
             throw new IOException("Simulation service returned an unsuccessful response");
         }
diff --git a/app/deliverable/webconsole/src/apps/console/src/enums/authority.ts b/app/deliverable/webconsole/src/apps/console/src/enums/authority.ts
index f4ebbc5..f87f820 100644
--- a/app/deliverable/webconsole/src/apps/console/src/enums/authority.ts
+++ b/app/deliverable/webconsole/src/apps/console/src/enums/authority.ts
@@ -6,6 +6,7 @@ export enum Authority {
   CUSTOMER_USER = 'CUSTOMER_USER',
   PRE_VERIFICATION_TOKEN = 'PRE_VERIFICATION_TOKEN',
   REFRESH_TOKEN = 'REFRESH_TOKEN',
+  SIMULATION_ENGINEER = 'SIMULATION_ENGINEER',
   SYS_ADMIN = 'SYS_ADMIN',
   TENANT_ADMIN = 'TENANT_ADMIN',
 }
diff --git a/app/deliverable/webconsole/src/apps/console/src/store/auth.ts b/app/deliverable/webconsole/src/apps/console/src/store/auth.ts
index 691c2d1..162d1b4 100644
--- a/app/deliverable/webconsole/src/apps/console/src/store/auth.ts
+++ b/app/deliverable/webconsole/src/apps/console/src/store/auth.ts
@@ -70,7 +70,7 @@ export const useAuthStore = defineStore('auth', () => {
       (pair.scope && pair.scope !== scope) ||
       (!restricted &&
         (!pair.refreshToken ||
-          !['CUSTOMER_USER', 'SYS_ADMIN', 'TENANT_ADMIN'].includes(scope)))
+          !['CUSTOMER_USER', 'SIMULATION_ENGINEER', 'SYS_ADMIN', 'TENANT_ADMIN'].includes(scope)))
     )
       throw new Error($t('authentication.session.invalid'));
     resetRoutes();
```

## 工具调用 · `read`

调用 ID：`call_00_Sopa8hKThq58lX0Kysca0962`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java"
}
```

### 实际结果 · `read` · `call_00_Sopa8hKThq58lX0Kysca0962`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.fasterxml.jackson.core.JsonProcessingException;
4: import com.fasterxml.jackson.databind.JsonNode;
5: import com.fasterxml.jackson.databind.ObjectMapper;
6: import com.sconnect.server.service.simulation.SimulationClient;
7: import org.springframework.beans.factory.annotation.Value;
8: import org.springframework.http.ResponseEntity;
9: import org.springframework.security.access.prepost.PreAuthorize;
10: import org.springframework.web.bind.annotation.PostMapping;
11: import org.springframework.web.bind.annotation.RequestBody;
12: import org.springframework.web.bind.annotation.RequestMapping;
13: import org.springframework.web.bind.annotation.RestController;
14: 
15: import java.io.IOException;
16: import java.net.URI;
17: import java.net.http.HttpTimeoutException;
18: import java.time.Duration;
19: import java.util.ArrayList;
20: import java.util.List;
21: import java.util.Map;
22: 
23: @RestController
24: @RequestMapping("/api/simulation")
25: public class SimulationController {
26:     private static final String CASE_ID = "two-bus-20kv-v1";
27:     private final SimulationClient client;
28:     private final ObjectMapper mapper;
29: 
30:     public SimulationController(ObjectMapper mapper,
31:             @Value("${simulation.endpoint:http://simulation:8080/simulate}") URI endpoint,
32:             @Value("${simulation.connect-timeout-ms:2000}") int connectMs,
33:             @Value("${simulation.request-timeout-ms:5000}") int requestMs) {
34:         this.mapper = mapper;
35:         this.client = new SimulationClient(endpoint, Duration.ofMillis(connectMs), Duration.ofMillis(requestMs));
36:     }
37: 
38:     @PostMapping("/run")
39:     @PreAuthorize("hasAuthority('SIMULATION_ENGINEER') and principal.id != null and principal.tenantId != null and !principal.tenantId.isNullUid()")
40:     public ResponseEntity<?> run(@RequestBody JsonNode input) {
41:         if (input == null || !input.isObject()) {
42:             return error(400, "INVALID_INPUT");
43:         }
44:         boolean fixedCase = input.size() == 1 && CASE_ID.equals(input.path("caseId").textValue());
45:         if (!input.isEmpty() && !fixedCase) {
46:             return error(400, "INVALID_INPUT");
47:         }
48:         try {
49:             JsonNode result = mapper.readTree(client.run(mapper.writeValueAsString(Map.of("caseId", CASE_ID))));
50:             if (result == null || !result.path("converged").isBoolean()
51:                     || !CASE_ID.equals(result.path("caseId").textValue())) {
52:                 return error(502, "INVALID_SIMULATION_RESULT");
53:             }
54:             if (!result.get("converged").booleanValue()) {
55:                 return error(422, "NOT_CONVERGED");
56:             }
57:             var buses = rows(result.path("buses"), "voltagePu");
58:             var lines = rows(result.path("lines"), "loadingPercent");
59:             if (buses == null || lines == null) {
60:                 return error(502, "INVALID_SIMULATION_RESULT");
61:             }
62:             return ResponseEntity.ok(Map.of("caseId", CASE_ID, "converged", true, "buses", buses, "lines", lines));
63:         } catch (SimulationClient.NotConvergedException e) {
64:             return error(422, "NOT_CONVERGED");
65:         } catch (HttpTimeoutException e) {
66:             return error(504, "SIMULATION_TIMEOUT");
67:         } catch (JsonProcessingException e) {
68:             return error(502, "INVALID_SIMULATION_RESULT");
69:         } catch (IOException e) {
70:             return error(502, "SIMULATION_UNAVAILABLE");
71:         } catch (InterruptedException e) {
72:             Thread.currentThread().interrupt();
73:             return error(503, "SIMULATION_INTERRUPTED");
74:         }
75:     }
76: 
77:     private List<Map<String, Object>> rows(JsonNode records, String metric) {
78:         if (!records.isArray() || records.isEmpty()) return null;
79:         var rows = new ArrayList<Map<String, Object>>();
80:         for (JsonNode record : records) {
81:             var id = record.path("id");
82:             var value = record.path(metric);
83:             if (!id.isTextual() || id.textValue().isBlank() || !value.isNumber() || !Double.isFinite(value.doubleValue())) {
84:                 return null;
85:             }
86:             rows.add(Map.of("id", id.textValue(), metric, value.doubleValue()));
87:         }
88:         return rows;
89:     }
90: 
91:     private ResponseEntity<?> error(int status, String code) {
92:         return ResponseEntity.status(status).body(Map.of("code", code));
93:     }
94: }

(End of file - total 94 lines)
</content>
```

## 工具调用 · `bash`

调用 ID：`call_01_WME3EcvNLYXRqyM7MAkE4647`

```text
{
  "description": "List untracked dao/test files",
  "command": "ls -R app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/ app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/ | head -50; env GIT_CONFIG_COUNT=0 git status --short --untracked-files=all | grep '^??'"
}
```

### 实际结果 · `bash` · `call_01_WME3EcvNLYXRqyM7MAkE4647`

```text
app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/:
CustomerAssignmentRoutesTest.java
ReportStoreContractTest.java
SimulationControllerTest.java
SimulationJwtTest.java
UserRoleAssignmentTest.java

app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/:
service

app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao//service:
validator

app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao//service/validator:
SimulationEngineerValidatorTest.java
?? app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/UserRoleAssignmentTest.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/service/validator/SimulationEngineerValidatorTest.java
?? docs/backend-sprint1.md
?? records/sprint-1/B1/20261214-completion/README.md
?? records/sprint-1/B1/20261214-completion/SHA256SUMS.txt
?? records/sprint-1/B1/20261214-completion/application-tests.exit
?? records/sprint-1/B1/20261214-completion/application-tests.txt
?? records/sprint-1/B1/20261214-completion/controller-green.exit
?? records/sprint-1/B1/20261214-completion/controller-green.txt
?? records/sprint-1/B1/20261214-completion/controller-red.exit
?? records/sprint-1/B1/20261214-completion/controller-red.txt
?? records/sprint-1/B1/20261214-completion/core-application.exit
?? records/sprint-1/B1/20261214-completion/core-application.txt
?? records/sprint-1/B1/20261214-completion/core-install-all.exit
?? records/sprint-1/B1/20261214-completion/core-install-all.txt
?? records/sprint-1/B1/20261214-completion/core-install.exit
?? records/sprint-1/B1/20261214-completion/core-install.txt
?? records/sprint-1/B1/20261214-completion/core-package.exit
?? records/sprint-1/B1/20261214-completion/core-package.txt
?? records/sprint-1/B1/20261214-completion/core-start-final.exit
?? records/sprint-1/B1/20261214-completion/core-start-final.txt
?? records/sprint-1/B1/20261214-completion/dao-testjar.exit
?? records/sprint-1/B1/20261214-completion/dao-testjar.txt
?? records/sprint-1/B1/20261214-completion/downstream_stub.py
?? records/sprint-1/B1/20261214-completion/http-downstream.exit
?? records/sprint-1/B1/20261214-completion/http-downstream.txt
?? records/sprint-1/B1/20261214-completion/http-live.exit
?? records/sprint-1/B1/20261214-completion/http-live.txt
?? records/sprint-1/B1/20261214-completion/http-recovery.exit
?? records/sprint-1/B1/20261214-completion/http-recovery.txt
?? records/sprint-1/B1/20261214-completion/install-attempt-image-failure.exit
?? records/sprint-1/B1/20261214-completion/install-attempt-image-failure.txt
?? records/sprint-1/B1/20261214-completion/install-data-repair.json
?? records/sprint-1/B1/20261214-completion/install-fresh-db-1.exit
?? records/sprint-1/B1/20261214-completion/install-fresh-db-1.txt
?? records/sprint-1/B1/20261214-completion/install-fresh-db-final.exit
?? records/sprint-1/B1/20261214-completion/install-fresh-db-final.txt
?? records/sprint-1/B1/20261214-completion/provision.exit
?? records/sprint-1/B1/20261214-completion/provision.txt
?? records/sprint-1/B1/20261214-completion/provision_live.py
?? records/sprint-1/B1/20261214-completion/verify_downstream.py
?? records/sprint-1/B1/20261214-completion/verify_sprint1.py
?? records/sprint-1/B1/20261214-local/AuthorityCheck.java
?? records/sprint-1/B1/20261214-local/README.md
?? records/sprint-1/B1/20261214-local/SimulationS1IT.java
?? records/sprint-1/B1/20261214-local/client-regression.txt
?? records/sprint-1/B1/20261214-local/controller-tests.txt
?? records/sprint-1/B1/20261214-local/dsh-preflight.txt
?? records/sprint-1/B1/20261214-local/environment.txt
?? records/sprint-1/B1/20261214-local/focused-maven.txt
?? records/sprint-1/B1/20261214-local/focused-pom.xml
?? records/sprint-1/B1/20261214-local/jwt-focused-pom.xml
?? records/sprint-1/B1/20261214-local/jwt-test.txt
?? records/sprint-1/B1/20261214-local/maven-offline.txt
?? records/sprint-1/B1/20261214-local/maven-online.txt
?? records/sprint-1/B1/20261214-local/maven-retry.txt
?? records/sprint-1/B1/20261214-local/mqtt-prerequisite.txt
?? records/sprint-1/B1/20261214-local/postgres-events.txt
?? records/sprint-1/B1/20261214-local/postgres-image.txt
?? records/sprint-1/B1/20261214-local/postgres-init.txt
?? records/sprint-1/B1/20261214-local/role-green.txt
?? records/sprint-1/B1/20261214-local/role-red.txt
?? records/sprint-1/B1/20261214-local/run-focused.sh
?? records/sprint-1/B1/20261214-local/run-jwt.sh
?? records/sprint-1/B1/20261214-local/run-s1.py
?? records/sprint-1/B1/20261214-local/s1-final.txt
?? records/sprint-1/B1/20261214-local/s1-install.txt
?? records/sprint-1/B1/20261214-local/s1-integration.txt
?? records/sprint-1/B1/20261214-local/s1-reference.json
?? records/sprint-1/B1/20261214-local/verify_live.py
?? records/sprint-1/B1/20261214-local/winsw-prerequisite.txt
```

## 工具调用 · `read`

调用 ID：`call_00_mO4fFGBqKMENz37F1MdR0566`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/UserRoleAssignmentTest.java"
}
```

## 工具调用 · `read`

调用 ID：`call_01_EjI910BM6KAEgWAZhN502147`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java"
}
```

## 工具调用 · `read`

调用 ID：`call_02_9bEL7j1teQwKUIje2Qkq5519`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/service/validator/SimulationEngineerValidatorTest.java"
}
```

### 实际结果 · `read` · `call_00_mO4fFGBqKMENz37F1MdR0566`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/UserRoleAssignmentTest.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.sconnect.rule.engine.api.MailService;
4: import com.sconnect.server.common.data.User;
5: import com.sconnect.server.common.data.exception.SconnectErrorCode;
6: import com.sconnect.server.common.data.exception.SconnectException;
7: import com.sconnect.server.common.data.id.TenantId;
8: import com.sconnect.server.common.data.id.UserId;
9: import com.sconnect.server.common.data.security.Authority;
10: import com.sconnect.server.dao.entity.EntityService;
11: import com.sconnect.server.service.entitiy.user.ScUserService;
12: import com.sconnect.server.service.query.EntityQueryService;
13: import com.sconnect.server.service.security.model.SecurityUser;
14: import com.sconnect.server.service.security.model.token.JwtTokenFactory;
15: import com.sconnect.server.service.security.permission.UserPermissionsService;
16: import org.junit.jupiter.api.AfterEach;
17: import org.junit.jupiter.api.Test;
18: import org.springframework.context.ApplicationEventPublisher;
19: import org.springframework.security.authentication.TestingAuthenticationToken;
20: import org.springframework.security.core.context.SecurityContextHolder;
21: 
22: import java.util.UUID;
23: 
24: import static org.junit.jupiter.api.Assertions.assertEquals;
25: import static org.junit.jupiter.api.Assertions.assertThrows;
26: import static org.mockito.Mockito.mock;
27: 
28: class UserRoleAssignmentTest {
29:     private static final TenantId TENANT = TenantId.fromUUID(UUID.randomUUID());
30: 
31:     private final UserController controller = new UserController(
32:             mock(MailService.class),
33:             mock(UserPermissionsService.class),
34:             mock(JwtTokenFactory.class),
35:             mock(ApplicationEventPublisher.class),
36:             mock(ScUserService.class),
37:             mock(EntityQueryService.class),
38:             mock(EntityService.class));
39: 
40:     @AfterEach
41:     void clearSecurityContext() {
42:         SecurityContextHolder.clearContext();
43:     }
44: 
45:     @Test
46:     void ordinaryUsersAndSystemAdministratorsCannotAssignEngineerRole() {
47:         for (Authority caller : new Authority[]{Authority.CUSTOMER_USER, Authority.SYS_ADMIN}) {
48:             authenticate(caller, TENANT);
49:             assertDenied(engineer(TENANT));
50:         }
51:     }
52: 
53:     @Test
54:     void tenantAdministratorCannotAssignEngineerToAnotherTenant() {
55:         authenticate(Authority.TENANT_ADMIN, TENANT);
56:         assertDenied(engineer(TenantId.fromUUID(UUID.randomUUID())));
57:     }
58: 
59:     private void authenticate(Authority authority, TenantId tenantId) {
60:         var principal = new SecurityUser(new UserId(UUID.randomUUID()));
61:         principal.setAuthority(authority);
62:         principal.setTenantId(tenantId);
63:         SecurityContextHolder.getContext().setAuthentication(
64:                 new TestingAuthenticationToken(principal, null, authority.name()));
65:     }
66: 
67:     private void assertDenied(User user) {
68:         var error = assertThrows(SconnectException.class,
69:                 () -> controller.saveUser(user, false, null, null, null));
70:         assertEquals(SconnectErrorCode.PERMISSION_DENIED, error.getErrorCode());
71:     }
72: 
73:     private static User engineer(TenantId tenantId) {
74:         var user = new User();
75:         user.setEmail("engineer@example.invalid");
76:         user.setAuthority(Authority.SIMULATION_ENGINEER);
77:         user.setTenantId(tenantId);
78:         return user;
79:     }
80: }

(End of file - total 80 lines)
</content>
```

### 实际结果 · `read` · `call_01_EjI910BM6KAEgWAZhN502147`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.sconnect.server.common.data.id.TenantId;
4: import com.sconnect.server.common.data.id.UserId;
5: import com.sconnect.server.common.data.security.Authority;
6: import com.sconnect.server.common.data.security.model.JwtSettings;
7: import com.sconnect.server.service.security.auth.jwt.settings.JwtSettingsService;
8: import com.sconnect.server.service.security.model.SecurityUser;
9: import com.sconnect.server.service.security.model.UserPrincipal;
10: import com.sconnect.server.service.security.model.token.JwtTokenFactory;
11: import com.sconnect.server.service.security.permission.UserPermissionsService;
12: import org.junit.jupiter.api.Test;
13: import org.springframework.security.core.AuthenticationException;
14: import java.security.SecureRandom;
15: import java.util.Base64;
16: import java.util.UUID;
17: import static org.junit.jupiter.api.Assertions.*;
18: import static org.mockito.Mockito.*;
19: 
20: class SimulationJwtTest {
21:     private JwtTokenFactory factory() {
22:         byte[] key = new byte[64];
23:         new SecureRandom().nextBytes(key);
24:         var settings = mock(JwtSettingsService.class);
25:         when(settings.getJwtSettings()).thenReturn(new JwtSettings(120, 600, "course-test", Base64.getEncoder().encodeToString(key)));
26:         return new JwtTokenFactory(settings, mock(UserPermissionsService.class));
27:     }
28: 
29:     @Test
30:     void signedTokensPreserveIdentityTenantAndRole() {
31:         var factory = factory();
32:         for (var role : new Authority[]{Authority.SIMULATION_ENGINEER, Authority.TENANT_ADMIN, Authority.CUSTOMER_USER, Authority.SYS_ADMIN}) {
33:             var user = new SecurityUser(new UserId(UUID.randomUUID()));
34:             user.setEmail("qa@example.invalid");
35:             user.setUserPrincipal(new UserPrincipal(UserPrincipal.Type.USER_NAME, user.getEmail()));
36:             user.setTenantId(role == Authority.SYS_ADMIN ? TenantId.SYS_TENANT_ID : TenantId.fromUUID(UUID.randomUUID()));
37:             user.setAuthority(role);
38:             user.setEnabled(true);
39:             String token = factory.createAccessJwtToken(user).token();
40:             var decoded = factory.parseAccessJwtToken(token);
41:             assertEquals(user.getId(), decoded.getId());
42:             assertEquals(user.getTenantId(), decoded.getTenantId());
43:             assertEquals(role, decoded.getAuthority());
44:             assertEquals(role.name(), decoded.getAuthorities().iterator().next().getAuthority());
45:             assertThrows(AuthenticationException.class, () -> factory().parseAccessJwtToken(token));
46:         }
47:     }
48: }

(End of file - total 48 lines)
</content>
```

### 实际结果 · `read` · `call_02_9bEL7j1teQwKUIje2Qkq5519`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/service/validator/SimulationEngineerValidatorTest.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.dao.service.validator;
2: 
3: import com.sconnect.server.common.data.User;
4: import com.sconnect.server.common.data.id.CustomerId;
5: import com.sconnect.server.common.data.id.EntityId;
6: import com.sconnect.server.common.data.id.TenantId;
7: import com.sconnect.server.common.data.security.Authority;
8: import com.sconnect.server.dao.customer.CustomerDao;
9: import com.sconnect.server.dao.tenant.TenantService;
10: import com.sconnect.server.exception.DataValidationException;
11: import org.junit.jupiter.api.BeforeEach;
12: import org.junit.jupiter.api.Test;
13: import org.springframework.test.util.ReflectionTestUtils;
14: 
15: import java.util.UUID;
16: 
17: import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
18: import static org.junit.jupiter.api.Assertions.assertThrows;
19: import static org.mockito.Mockito.mock;
20: import static org.mockito.Mockito.verifyNoInteractions;
21: import static org.mockito.Mockito.when;
22: 
23: class SimulationEngineerValidatorTest {
24:     private static final TenantId TENANT = TenantId.fromUUID(UUID.randomUUID());
25:     private static final TenantId OTHER_TENANT = TenantId.fromUUID(UUID.randomUUID());
26: 
27:     private final TenantService tenants = mock(TenantService.class);
28:     private final CustomerDao customers = mock(CustomerDao.class);
29:     private final TestValidator validator = new TestValidator();
30: 
31:     private static class TestValidator extends UserDataValidator {
32:         void check(TenantId requestTenant, User user) {
33:             validateDataImpl(requestTenant, user);
34:         }
35:     }
36: 
37:     @BeforeEach
38:     void setUp() {
39:         ReflectionTestUtils.setField(validator, "tenantService", tenants);
40:         ReflectionTestUtils.setField(validator, "customerDao", customers);
41:         when(tenants.tenantExists(TENANT)).thenReturn(true);
42:     }
43: 
44:     @Test
45:     void engineerMustBelongOnlyToTheCurrentTenant() {
46:         assertDoesNotThrow(() -> validator.check(TENANT, engineer(TENANT)));
47: 
48:         assertThrows(DataValidationException.class, () -> validator.check(TENANT, engineer(OTHER_TENANT)));
49:         assertThrows(DataValidationException.class, () -> validator.check(TENANT, engineer(TenantId.SYS_TENANT_ID)));
50: 
51:         var withoutTenant = engineer(null);
52:         assertThrows(DataValidationException.class, () -> validator.check(TENANT, withoutTenant));
53:         verifyNoInteractions(customers);
54:     }
55: 
56:     @Test
57:     void engineerCannotBeAssignedToACustomer() {
58:         var user = engineer(TENANT);
59:         user.setCustomerId(new CustomerId(UUID.randomUUID()));
60:         assertThrows(DataValidationException.class, () -> validator.check(TENANT, user));
61:         verifyNoInteractions(customers);
62:     }
63: 
64:     @Test
65:     void existingRoleValidationRemainsAvailable() {
66:         var tenantAdmin = user(Authority.TENANT_ADMIN, TENANT);
67:         tenantAdmin.setCustomerId(new CustomerId(EntityId.NULL_UUID));
68:         assertDoesNotThrow(() -> validator.check(TENANT, tenantAdmin));
69: 
70:         var sysAdmin = user(Authority.SYS_ADMIN, TenantId.SYS_TENANT_ID);
71:         sysAdmin.setCustomerId(new CustomerId(EntityId.NULL_UUID));
72:         assertDoesNotThrow(() -> validator.check(TENANT, sysAdmin));
73:     }
74: 
75:     private static User engineer(TenantId tenantId) {
76:         return user(Authority.SIMULATION_ENGINEER, tenantId);
77:     }
78: 
79:     private static User user(Authority authority, TenantId tenantId) {
80:         var user = new User();
81:         user.setEmail("role-check@example.invalid");
82:         user.setAuthority(authority);
83:         user.setTenantId(tenantId);
84:         return user;
85:     }
86: }

(End of file - total 86 lines)
</content>
```

## 工具调用 · `read`

调用 ID：`call_00_V3QJxI9hrQvxbobynFiT3432`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java"
}
```

## 工具调用 · `read`

调用 ID：`call_01_vjzc7nRgcdOdWJLRmUTa3553`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java"
}
```

## 工具调用 · `read`

调用 ID：`call_02_wmph2Y8CPEilqDtncilM9772`

```text
{
  "file_path": "app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java"
}
```

### 实际结果 · `read` · `call_00_V3QJxI9hrQvxbobynFiT3432`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.fasterxml.jackson.databind.ObjectMapper;
4: import com.sun.net.httpserver.HttpServer;
5: import org.junit.jupiter.api.AfterEach;
6: import org.junit.jupiter.api.BeforeEach;
7: import org.junit.jupiter.api.Test;
8: import org.springframework.aop.framework.ProxyFactory;
9: import org.springframework.security.access.AccessDeniedException;
10: import org.springframework.security.authentication.TestingAuthenticationToken;
11: import org.springframework.security.authorization.method.AuthorizationManagerBeforeMethodInterceptor;
12: import org.springframework.security.core.context.SecurityContextHolder;
13: 
14: import java.net.InetSocketAddress;
15: import java.net.URI;
16: import java.nio.charset.StandardCharsets;
17: import java.util.UUID;
18: 
19: import static org.junit.jupiter.api.Assertions.*;
20: 
21: class SimulationControllerTest {
22:     private final ObjectMapper mapper = new ObjectMapper();
23:     public record TestTenant(boolean nullUid) {
24:         public boolean isNullUid() { return nullUid; }
25:     }
26: 
27:     public record TestPrincipal(UUID id, TestTenant tenantId) {}
28: 
29:     private final TestPrincipal principal = new TestPrincipal(UUID.randomUUID(), new TestTenant(false));
30:     private HttpServer downstream;
31:     private SimulationController controller;
32:     private volatile String response;
33:     private volatile int calls;
34:     private volatile int status = 200;
35:     private volatile String sentCase;
36:     private volatile long delayMs;
37: 
38:     @BeforeEach
39:     void setup() throws Exception {
40:         downstream = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
41:         downstream.createContext("/run", exchange -> {
42:             try (exchange) {
43:                 calls++;
44:                 if (delayMs > 0) {
45:                     try {
46:                         Thread.sleep(delayMs);
47:                     } catch (InterruptedException e) {
48:                         Thread.currentThread().interrupt();
49:                         return;
50:                     }
51:                 }
52:                 sentCase = mapper.readTree(exchange.getRequestBody()).path("caseId").asText();
53:                 byte[] bytes = response.getBytes(StandardCharsets.UTF_8);
54:                 exchange.sendResponseHeaders(status, bytes.length);
55:                 exchange.getResponseBody().write(bytes);
56:             }
57:         });
58:         downstream.start();
59:         var uri = URI.create("http://127.0.0.1:" + downstream.getAddress().getPort() + "/run");
60:         controller = new SimulationController(mapper, uri, 1000, 2000);
61:     }
62: 
63:     @AfterEach
64:     void stop() {
65:         SecurityContextHolder.clearContext();
66:         downstream.stop(0);
67:     }
68: 
69:     @Test
70:     void methodSecurityDeniesOtherRolesBeforeDispatch() throws Exception {
71:         var factory = new ProxyFactory(controller);
72:         factory.setProxyTargetClass(true);
73:         factory.addAdvisor(AuthorizationManagerBeforeMethodInterceptor.preAuthorize());
74:         var secured = (SimulationController) factory.getProxy();
75:         for (String role : new String[]{"CUSTOMER_USER", "SYS_ADMIN", "TENANT_ADMIN"}) {
76:             SecurityContextHolder.getContext().setAuthentication(new TestingAuthenticationToken(principal, null, role));
77:             assertThrows(AccessDeniedException.class, () -> secured.run(mapper.createObjectNode()));
78:         }
79:         var invalidTenant = new TestPrincipal(UUID.randomUUID(), new TestTenant(true));
80:         SecurityContextHolder.getContext().setAuthentication(new TestingAuthenticationToken(invalidTenant, null, "SIMULATION_ENGINEER"));
81:         assertThrows(AccessDeniedException.class, () -> secured.run(mapper.createObjectNode()));
82:         assertEquals(0, calls);
83:         SecurityContextHolder.getContext().setAuthentication(new TestingAuthenticationToken(principal, null, "SIMULATION_ENGINEER"));
84:         status = 422;
85:         response = "{}";
86:         assertEquals(422, secured.run(mapper.createObjectNode()).getStatusCode().value());
87:     }
88: 
89:     @Test
90:     void fixedCaseReturnsOnlyPublicFields() throws Exception {
91:         response = """
92:                 {"caseId":"two-bus-20kv-v1","converged":true,"buses":[{"id":"b1","voltagePu":1.02}],"lines":[{"id":"l1","loadingPercent":42.3}],"diagnostics":"internal"}
93:                 """;
94:         var actual = controller.run(mapper.createObjectNode());
95:         assertEquals("two-bus-20kv-v1", sentCase);
96:         assertEquals(200, actual.getStatusCode().value());
97:         var body = mapper.valueToTree(actual.getBody());
98:         assertEquals(1.02, body.at("/buses/0/voltagePu").asDouble());
99:         assertFalse(body.has("diagnostics"));
100:     }
101: 
102:     @Test
103:     void unexpectedFieldsAreRejectedBeforeCallingService() throws Exception {
104:         for (String key : new String[]{"tenantId", "userId", "loadMultiplier"}) {
105:             assertEquals(400, controller.run(mapper.createObjectNode().put(key, "invalid")).getStatusCode().value());
106:         }
107:         assertEquals(0, calls);
108:     }
109: 
110:     @Test
111:     void nullBodyIsRejectedBeforeCallingService() throws Exception {
112:         var actual = controller.run(null);
113:         assertEquals(400, actual.getStatusCode().value());
114:         assertEquals("INVALID_INPUT", mapper.valueToTree(actual.getBody()).path("code").asText());
115:         assertEquals(0, calls);
116:     }
117: 
118:     @Test
119:     void distinguishesNonConvergenceFromBrokenServiceResponse() throws Exception {
120:         status = 422;
121:         response = "{}";
122:         assertEquals(422, controller.run(mapper.createObjectNode()).getStatusCode().value());
123:         status = 200;
124:         for (String invalid : new String[]{"{}", "malformed", "{\"converged\":true}"}) {
125:             response = invalid;
126:             assertEquals(502, controller.run(mapper.createObjectNode()).getStatusCode().value());
127:         }
128:     }
129: 
130:     @Test
131:     void mapsServiceFailureAndTimeoutWithoutReturningDownstreamDetails() throws Exception {
132:         status = 503;
133:         response = "{\"error\":{\"message\":\"http://internal.invalid secret-token stack-trace\"}}";
134:         var unavailable = controller.run(mapper.createObjectNode());
135:         assertEquals(502, unavailable.getStatusCode().value());
136:         assertEquals("{\"code\":\"SIMULATION_UNAVAILABLE\"}", mapper.writeValueAsString(unavailable.getBody()));
137: 
138:         var uri = URI.create("http://127.0.0.1:" + downstream.getAddress().getPort() + "/run");
139:         var shortRequestController = new SimulationController(mapper, uri, 1000, 100);
140:         delayMs = 500;
141:         var timedOut = shortRequestController.run(mapper.createObjectNode());
142:         assertEquals(504, timedOut.getStatusCode().value());
143:         assertEquals("{\"code\":\"SIMULATION_TIMEOUT\"}", mapper.writeValueAsString(timedOut.getBody()));
144:     }
145: }

(End of file - total 145 lines)
</content>
```

### 实际结果 · `read` · `call_01_vjzc7nRgcdOdWJLRmUTa3553`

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
10: 
11: /** The endpoint comes from service configuration. Callers supply validated JSON. */
12: public final class SimulationClient {
13:     public static final class NotConvergedException extends IOException {
14:         public NotConvergedException() {
15:             super("Simulation did not converge");
16:         }
17:     }
18: 
19:     private final HttpClient client;
20:     private final URI endpoint;
21:     private final Duration requestTimeout;
22: 
23:     public SimulationClient(URI endpoint, Duration connectTimeout, Duration requestTimeout) {
24:         this.client = HttpClient.newBuilder().connectTimeout(connectTimeout).build();
25:         this.endpoint = endpoint;
26:         this.requestTimeout = requestTimeout;
27:     }
28: 
29:     public String run(String json) throws IOException, InterruptedException {
30:         HttpRequest request = HttpRequest.newBuilder(endpoint)
31:                 .timeout(requestTimeout)
32:                 .header("Content-Type", "application/json")
33:                 .header("Accept", "application/json")
34:                 .POST(HttpRequest.BodyPublishers.ofString(json))
35:                 .build();
36:         HttpResponse<String> response;
37:         try {
38:             response = client.send(request, HttpResponse.BodyHandlers.ofString());
39:         } catch (HttpTimeoutException e) {
40:             throw new HttpTimeoutException("Simulation service timed out");
41:         } catch (IOException e) {
42:             throw new IOException("Simulation service unavailable");
43:         }
44:         if (response.statusCode() == 422) {
45:             throw new NotConvergedException();
46:         }
47:         if (response.statusCode() != 200) {
48:             throw new IOException("Simulation service returned an unsuccessful response");
49:         }
50:         return response.body();
51:     }
52: }

(End of file - total 52 lines)
</content>
```

### 实际结果 · `read` · `call_02_wmph2Y8CPEilqDtncilM9772`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java</path>
<type>file</type>
<content>
1: // SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
2: // SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
3: // SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
4: package com.sconnect.server.dao.service.validator;
5: 
6: import org.springframework.beans.factory.annotation.Autowired;
7: import org.springframework.context.annotation.Lazy;
8: import org.springframework.stereotype.Component;
9: import com.sconnect.server.common.data.Customer;
10: import com.sconnect.server.common.data.EntityType;
11: import com.sconnect.server.common.data.StringUtils;
12: import com.sconnect.server.common.data.User;
13: import com.sconnect.server.common.data.id.CustomerId;
14: import com.sconnect.server.common.data.id.TenantId;
15: import com.sconnect.server.common.data.security.Authority;
16: import com.sconnect.server.dao.customer.CustomerDao;
17: import com.sconnect.server.dao.model.ModelConstants;
18: import com.sconnect.server.dao.service.DataValidator;
19: import com.sconnect.server.dao.tenant.TenantService;
20: import com.sconnect.server.dao.user.UserDao;
21: import com.sconnect.server.dao.user.UserService;
22: import com.sconnect.server.exception.DataValidationException;
23: 
24: @Component
25: public class UserDataValidator extends DataValidator<User> {
26: 
27:     @Autowired
28:     private UserDao userDao;
29: 
30:     @Autowired
31:     @Lazy
32:     private UserService userService;
33: 
34:     @Autowired
35:     private CustomerDao customerDao;
36: 
37:     @Autowired
38:     @Lazy
39:     private TenantService tenantService;
40: 
41:     @Override
42:     protected void validateCreate(TenantId tenantId, User user) {
43:         if (!user.getTenantId().getId().equals(ModelConstants.NULL_UUID)) {
44:             validateNumberOfEntitiesPerTenant(tenantId, EntityType.USER);
45:         }
46:     }
47: 
48:     @Override
49:     protected User validateUpdate(TenantId tenantId, User user) {
50:         User old = userDao.findById(user.getTenantId(), user.getId().getId());
51:         if (old == null) {
52:             throw new DataValidationException("Can't update non existing user!");
53:         }
54:         if (!old.getTenantId().equals(user.getTenantId())) {
55:             throw new DataValidationException("Can't update user tenant id!");
56:         }
57:         if (!old.getAuthority().equals(user.getAuthority())) {
58:             throw new DataValidationException("Can't update user authority!");
59:         }
60:         if (!old.getCustomerId().equals(user.getCustomerId())) {
61:             throw new DataValidationException("Can't update user customer id!");
62:         }
63:         return old;
64:     }
65: 
66:     @Override
67:     protected void validateDataImpl(TenantId requestTenantId, User user) {
68:         if (StringUtils.isEmpty(user.getEmail())) {
69:             throw new DataValidationException("User email should be specified!");
70:         }
71: 
72:         validateEmail(user.getEmail());
73: 
74:         Authority authority = user.getAuthority();
75:         if (authority == null) {
76:             throw new DataValidationException("User authority isn't defined!");
77:         }
78:         TenantId tenantId = user.getTenantId();
79:         if (tenantId == null) {
80:             tenantId = TenantId.fromUUID(ModelConstants.NULL_UUID);
81:             user.setTenantId(tenantId);
82:         }
83:         CustomerId customerId = user.getCustomerId();
84:         if (customerId == null) {
85:             customerId = new CustomerId(ModelConstants.NULL_UUID);
86:             user.setCustomerId(customerId);
87:         }
88: 
89:         switch (authority) {
90:             case SYS_ADMIN:
91:                 if (!tenantId.getId().equals(ModelConstants.NULL_UUID)
92:                         || !customerId.getId().equals(ModelConstants.NULL_UUID)) {
93:                     throw new DataValidationException("System administrator can't be assigned neither to tenant nor to customer!");
94:                 }
95:                 break;
96:             case SIMULATION_ENGINEER:
97:                 if (tenantId.isNullUid() || !customerId.isNullUid() || !tenantId.equals(requestTenantId)) {
98:                     throw new DataValidationException("Simulation engineer requires the current tenant and no customer!");
99:                 }
100:                 break;
101:             case TENANT_ADMIN:
102:                 if (tenantId.getId().equals(ModelConstants.NULL_UUID)) {
103:                     throw new DataValidationException("Tenant administrator should be assigned to tenant!");
104:                 } else if (!customerId.getId().equals(ModelConstants.NULL_UUID)) {
105:                     throw new DataValidationException("Tenant administrator can't be assigned to customer!");
106:                 }
107:                 break;
108:             case CUSTOMER_USER:
109:                 if (tenantId.getId().equals(ModelConstants.NULL_UUID)
110:                         || customerId.getId().equals(ModelConstants.NULL_UUID)) {
111:                     throw new DataValidationException("Customer user should be assigned to customer!");
112:                 }
113:                 break;
114:             default:
115:                 break;
116:         }
117: 
118:         if (!tenantId.getId().equals(ModelConstants.NULL_UUID)) {
119:             if (!tenantService.tenantExists(user.getTenantId())) {
120:                 throw new DataValidationException("User is referencing to non-existent tenant!");
121:             }
122:         }
123:         if (!customerId.getId().equals(ModelConstants.NULL_UUID)) {
124:             Customer customer = customerDao.findById(tenantId, user.getCustomerId().getId());
125:             if (customer == null) {
126:                 throw new DataValidationException("User is referencing to non-existent customer!");
127:             } else if (!customer.getTenantId().getId().equals(tenantId.getId())) {
128:                 throw new DataValidationException("User can't be assigned to customer from different tenant!");
129:             }
130:         }
131:     }
132: }

(End of file - total 132 lines)
</content>
```

## 工具调用 · `bash`

调用 ID：`call_00_lJx8HjOayGOdKTSPvFP01892`

```text
{
  "description": "Read UserServiceImpl save flow",
  "command": "sed -n '180,300p' app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java"
}
```

### 实际结果 · `bash` · `call_00_lJx8HjOayGOdKTSPvFP01892`

```text
        return userDao.findByIdAsync(tenantId, userId.getId());
    }

    @Override
    public ListenableFuture<List<User>> findUsersByTenantIdAndIdsAsync(TenantId tenantId, List<UserId> userIds) {
        log.trace("Executing findUsersByTenantIdAndIdsAsync, tenantId [{}], userIds [{}]", tenantId, userIds);
        validateId(tenantId, id -> INCORRECT_TENANT_ID + id);
        validateIds(userIds, ids -> "Incorrect userIds " + ids);
        return userDao.findUsersByTenantIdAndIdsAsync(tenantId.getId(), toUUIDs(userIds));
    }

    @Override
    public List<User> findUsersByTenantIdAndIds(TenantId tenantId, List<UserId> userIds) {
        log.trace("Executing findUsersByTenantIdAndIds, tenantId [{}], userIds [{}]", tenantId, userIds);
        return userDao.findUsersByTenantIdAndIds(tenantId.getId(), toUUIDs(userIds));
    }

    @Override
    public User changeOwner(User user, EntityId targetOwnerId) {
        if (EntityType.CUSTOMER.equals(targetOwnerId.getEntityType())) {
            user.setAuthority(Authority.CUSTOMER_USER);
        } else if (EntityType.TENANT.equals(targetOwnerId.getEntityType())) {
            user.setAuthority(Authority.TENANT_ADMIN);
        } else {
            throw new DataValidationException("Invalid target owner id. Must be either CUSTOMER or TENANT!");
        }
        return saveUser(user.getTenantId(), user, false); // not validating because validator forbids authority change
    }

    @Override
    @Transactional
    public User saveUser(TenantId tenantId, User user) {
        return saveUser(tenantId, user, true);
    }

    @Override
    @Transactional
    public User saveUser(TenantId tenantId, User user, boolean doValidate) {
        return saveEntity(user, () -> doSaveUser(tenantId, user, doValidate));
    }

    private User doSaveUser(TenantId tenantId, User user, boolean doValidate) {
        log.trace("Executing saveUser [{}]", user);
        User oldUser = null;
        if (doValidate) {
            oldUser = userValidator.validate(user, candidate -> candidate.getAuthority() == Authority.SIMULATION_ENGINEER
                    ? tenantId : candidate.getTenantId());
        } else if (user.getId() != null) {
            oldUser = findUserById(tenantId, user.getId());
        }
        if (!userLoginCaseSensitive) {
            user.setEmail(user.getEmail().toLowerCase());
        }
        var evictEvent = new UserCacheEvictEvent(user.getTenantId(), user.getEmail(), oldUser != null ? oldUser.getEmail() : null);
        User savedUser;
        try {
            savedUser = userDao.saveAndFlush(user.getTenantId(), user);
            publishEvictEvent(evictEvent);
            if (user.getId() == null) {
                countService.publishCountEntityEvictEvent(savedUser.getTenantId(), EntityType.USER);
                UserCredentials userCredentials = new UserCredentials();
                userCredentials.setEnabled(false);
                userCredentials.setUserId(new UserId(savedUser.getUuidId()));
                userCredentials.setAdditionalInfo(JacksonUtil.newObjectNode());
                userCredentials = generateUserActivationToken(userCredentials);
                userCredentialsDao.save(user.getTenantId(), userCredentials);
                if (!user.getTenantId().isNullUid()) {
                    entityGroupService.addEntityToEntityGroupAll(user.getTenantId(), savedUser.getOwnerId(), savedUser.getId());
                }
            }
            eventPublisher.publishEvent(SaveEntityEvent.builder()
                    .tenantId(savedUser.getTenantId())
                    .entity(savedUser)
                    .oldEntity(oldUser)
                    .entityId(savedUser.getId())
                    .created(user.getId() == null).build());
        } catch (Exception t) {
            handleEvictEvent(evictEvent);
            checkConstraintViolation(t, "sc_user_email_key", "User with email '" + user.getEmail() + "' already present in database!");
            throw t;
        }
        return savedUser;
    }

    @Override
    public UserCredentials findUserCredentialsByUserId(TenantId tenantId, UserId userId) {
        log.trace("Executing findUserCredentialsByUserId [{}]", userId);
        validateId(userId, id -> INCORRECT_USER_ID + id);
        return userCredentialsDao.findByUserId(tenantId, userId.getId());
    }

    @Override
    public UserCredentials findUserCredentialsByActivateToken(TenantId tenantId, String activateToken) {
        log.trace("Executing findUserCredentialsByActivateToken [{}]", activateToken);
        validateString(activateToken, t -> "Incorrect activateToken " + t);
        return userCredentialsDao.findByActivateToken(tenantId, activateToken);
    }

    @Override
    public UserCredentials findUserCredentialsByResetToken(TenantId tenantId, String resetToken) {
        log.trace("Executing findUserCredentialsByResetToken [{}]", resetToken);
        validateString(resetToken, t -> "Incorrect resetToken " + t);
        return userCredentialsDao.findByResetToken(tenantId, resetToken);
    }

    @Override
    public UserCredentials saveUserCredentials(TenantId tenantId, UserCredentials userCredentials) {
        return saveUserCredentials(tenantId, userCredentials, true);
    }

    @Override
    public UserCredentials saveUserCredentials(TenantId tenantId, UserCredentials userCredentials, boolean doValidate) {
        log.trace("Executing saveUserCredentials [{}]", userCredentials);
        if (doValidate) {
            userCredentialsValidator.validate(userCredentials, data -> tenantId);
        }
        UserCredentials result = userCredentialsDao.save(tenantId, userCredentials);
        eventPublisher.publishEvent(ActionEntityEvent.builder()
                .tenantId(tenantId)
                .entityId(userCredentials.getUserId())
                .actionType(ActionType.CREDENTIALS_UPDATED).build());
```

## 工具调用 · `bash`

调用 ID：`call_01_948VYPfssQzHeXo7GLSw3501`

```text
{
  "description": "Read UserController saveUser area",
  "command": "sed -n '150,290p' app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java"
}
```

### 实际结果 · `bash` · `call_01_948VYPfssQzHeXo7GLSw3501`

```text
    }

    @ApiOperation(value = "Get User info (getUserInfoById)",
            notes = "Fetch the User info object based on the provided User Id. " +
                    "If the user has the authority of 'SYS_ADMIN', the server does not perform additional checks. " +
                    "If the user has the authority of 'TENANT_ADMIN', the server checks that the requested user is owned by the same tenant. " +
                    "If the user has the authority of 'CUSTOMER_USER', the server checks that the requested user is owned by the same customer.\n\n" + RBAC_READ_CHECK)
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @GetMapping(value = "/user/info/{userId}")
    public UserInfo getUserInfoById(
            @Parameter(description = USER_ID_PARAM_DESCRIPTION)
            @PathVariable(USER_ID) String strUserId) throws SconnectException {
        checkParameter(USER_ID, strUserId);
        UserId userId = new UserId(toUUID(strUserId));
        UserInfo user = checkUserInfoId(userId, Operation.READ);
        checkUserInfo(user);
        return user;
    }

    @ApiOperation(value = "Check Token Access Enabled (isUserTokenAccessEnabled)",
            notes = "Checks that the system is configured to allow administrators to impersonate themself as other users. " +
                    "If the user who performs the request has the authority of 'SYS_ADMIN', it is possible to login as any tenant administrator. " +
                    "If the user who performs the request has the authority of 'TENANT_ADMIN', it is possible to login as any customer user.\n\n" + RBAC_READ_CHECK)
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @GetMapping(value = "/user/tokenAccessEnabled")
    public boolean isUserTokenAccessEnabled() {
        return userTokenAccessEnabled;
    }

    @ApiOperation(value = "Get User Token (getUserToken)",
            notes = "Returns the token of the User based on the provided User Id. " +
                    "If the user who performs the request has the authority of 'SYS_ADMIN', it is possible to get the token of any tenant administrator. " +
                    "If the user who performs the request has the authority of 'TENANT_ADMIN', it is possible to get the token of any customer user that belongs to the same tenant. ")
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @GetMapping(value = "/user/{userId}/token")
    public JwtPair getUserToken(
            @Parameter(description = USER_ID_PARAM_DESCRIPTION)
            @PathVariable(USER_ID) String strUserId) throws SconnectException {
        checkParameter(USER_ID, strUserId);
        if (!userTokenAccessEnabled) {
            throw new SconnectException(YOU_DON_T_HAVE_PERMISSION_TO_PERFORM_THIS_OPERATION,
                    SconnectErrorCode.PERMISSION_DENIED);
        }
        UserId userId = new UserId(toUUID(strUserId));
        SecurityUser authUser = getCurrentUser();
        User user = checkUserId(userId, Operation.IMPERSONATE);
        UserPrincipal principal = new UserPrincipal(UserPrincipal.Type.USER_NAME, user.getEmail());
        UserCredentials credentials = userService.findUserCredentialsByUserId(authUser.getTenantId(), userId);
        MergedUserPermissions userPermissions = userPermissionsService.getMergedPermissions(authUser, false);
        SecurityUser securityUser = new SecurityUser(user, credentials.isEnabled(), principal, userPermissions);
        return tokenFactory.createTokenPair(securityUser);
    }

    @ApiOperation(value = "Save Or update User (saveUser)",
            notes = "Create or update the User. When creating user, platform generates User Id as " + UUID_WIKI_LINK +
                    "The newly created User Id will be present in the response. " +
                    "Specify existing User Id to update the device. " +
                    "Referencing non-existing User Id will cause 'Not Found' error." +
                    "\n\nDevice email is unique for entire platform setup.\n\n" +
                    "Remove 'id', 'tenantId' and optionally 'customerId' from the request body example (below) to create new User entity." +
                    RBAC_WRITE_CHECK)
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @PostMapping(value = "/user")
    public User saveUser(
            @Parameter(description = "A JSON value representing the User.", required = true)
            @RequestBody User user,
            @Parameter(description = "Send activation email (or use activation link)", schema = @Schema(defaultValue = "true"))
            @RequestParam(required = false, defaultValue = "true") boolean sendActivationMail,
            @RequestParam(name = "entityGroupId", required = false) String strEntityGroupId,
            @Parameter(description = "A list of entity group ids, separated by comma ','", array = @ArraySchema(schema = @Schema(type = "string")))
            @RequestParam(name = "entityGroupIds", required = false) String[] strEntityGroupIds,
            HttpServletRequest request) throws SconnectException {
        if (user.getAuthority() == Authority.SIMULATION_ENGINEER &&
                (getCurrentUser().getAuthority() != Authority.TENANT_ADMIN ||
                 (user.getTenantId() != null && !user.getTenantId().equals(getCurrentUser().getTenantId())))) {
            throw new SconnectException("Only the owning tenant administrator can manage simulation engineers",
                    SconnectErrorCode.PERMISSION_DENIED);
        }
        if (!Authority.SYS_ADMIN.equals(getCurrentUser().getAuthority())) {
            user.setTenantId(getCurrentUser().getTenantId());
        }

        List<EntityGroupId> entityGroupIds = new ArrayList<>();
        List<EntityGroup> entityGroups = new ArrayList<>();
        String[] groupIds = null;
        if (!StringUtils.isEmpty(strEntityGroupId)) {
            groupIds = new String[]{strEntityGroupId};
        } else if (strEntityGroupIds != null && strEntityGroupIds.length > 0) {
            groupIds = strEntityGroupIds;
        }
        if (groupIds != null) {
            for (String id : groupIds) {
                EntityGroupId entityGroupId = new EntityGroupId(toUUID(id));
                EntityGroup entityGroup = checkEntityGroupId(entityGroupId, Operation.READ);
                entityGroupIds.add(entityGroupId);
                entityGroups.add(entityGroup);
            }
        }

        if (user.getId() == null && getCurrentUser().getAuthority() != Authority.SYS_ADMIN &&
                (user.getCustomerId() == null || user.getCustomerId().isNullUid())) {
            if (!entityGroups.isEmpty() && entityGroups.get(0).getOwnerId().getEntityType() == EntityType.CUSTOMER) {
                user.setOwnerId(new CustomerId(entityGroups.get(0).getOwnerId().getId()));
            } else if (getCurrentUser().getAuthority() == Authority.CUSTOMER_USER) {
                user.setOwnerId(getCurrentUser().getCustomerId());
            }
        }

        if (getCurrentUser().getId().equals(user.getId())) {
            accessControlService.checkPermission(getCurrentUser(), Resource.PROFILE, Operation.WRITE);
        } else {
            checkEntityWithGroupIds(user.getId(), user, Resource.USER, entityGroupIds);
        }

        if (!accessControlService.hasPermission(getCurrentUser(), Resource.WHITE_LABELING, Operation.WRITE)) {
            String prevHomeDashboardId = null;
            boolean prevHideDashboardToolbar = true;
            if (user.getId() != null) {
                User prevUser = userService.findUserById(getTenantId(), user.getId());
                JsonNode additionalInfo = prevUser.getAdditionalInfo();
                if (additionalInfo != null && additionalInfo.hasNonNull(HOME_DASHBOARD_ID)) {
                    prevHomeDashboardId = additionalInfo.get(HOME_DASHBOARD_ID).asText();
                    if (additionalInfo.has(HOME_DASHBOARD_HIDE_TOOLBAR)) {
                        prevHideDashboardToolbar = additionalInfo.get(HOME_DASHBOARD_HIDE_TOOLBAR).asBoolean();
                    }
                }
            }
            JsonNode additionalInfo = user.getAdditionalInfo();
            if (additionalInfo == null) {
                additionalInfo = JacksonUtil.newObjectNode();
                user.setAdditionalInfo(additionalInfo);
            }
            ((ObjectNode) additionalInfo).put(HOME_DASHBOARD_ID, prevHomeDashboardId);
            ((ObjectNode) additionalInfo).put(HOME_DASHBOARD_HIDE_TOOLBAR, prevHideDashboardToolbar);
        }

        return scUserService.save(getTenantId(), getCurrentUser().getCustomerId(), getCurrentUser().getAuthority(),
                user, sendActivationMail, request, entityGroups, getCurrentUser());
    }

    @ApiOperation(value = "Send or re-send the activation email",
```

## 工具调用 · `bash`

调用 ID：`call_02_5vkn9i70hD1FDZrV9jLd2170`

```text
{
  "description": "Read DataValidator validate helpers",
  "command": "sed -n '1,200p' app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/DataValidator.java"
}
```

### 实际结果 · `bash` · `call_02_5vkn9i70hD1FDZrV9jLd2170`

```text
// SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
// SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
// SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
package com.sconnect.server.dao.service;

import com.fasterxml.jackson.databind.JsonNode;
import com.google.common.collect.Streams;
import lombok.extern.slf4j.Slf4j;
import org.apache.commons.io.FileUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.context.annotation.Lazy;
import com.sconnect.common.util.JacksonUtil;
import com.sconnect.server.common.data.BaseData;
import com.sconnect.server.common.data.DataConstants;
import com.sconnect.server.common.data.EntityType;
import com.sconnect.server.common.data.ExportableEntity;
import com.sconnect.server.common.data.HasTenantId;
import com.sconnect.server.common.data.StringUtils;
import com.sconnect.server.common.data.id.EntityId;
import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.dao.ExportableEntityDao;
import com.sconnect.server.dao.TenantEntityWithDataDao;
import com.sconnect.server.dao.usagerecord.ApiLimitService;
import com.sconnect.server.exception.DataValidationException;
import com.sconnect.server.exception.EntitiesLimitExceededException;

import java.net.MalformedURLException;
import java.net.URISyntaxException;
import java.net.URL;
import java.util.HashSet;
import java.util.Iterator;
import java.util.Locale;
import java.util.Set;
import java.util.function.BiFunction;
import java.util.function.Function;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

@Slf4j
public abstract class DataValidator<D extends BaseData<?>> {
    private static final Pattern EMAIL_PATTERN =
            Pattern.compile("^[A-Z0-9_!#$%&'*+/=?`{|}~^.-]+@[A-Z0-9.-]+\\.[A-Z]{2,}$", Pattern.CASE_INSENSITIVE);

    private static final Pattern QUEUE_PATTERN = Pattern.compile("^[a-zA-Z0-9_.\\-]+$");
    private static final String DOMAIN_REGEX = "^(((?!-))(xn--|_)?[a-z0-9-]{0,61}[a-z0-9]{1,1}\\.)*(xn--)?([a-z0-9][a-z0-9\\-]{0,60}|[a-z0-9-]{1,30}\\.[a-z]{2,})$";
    private static final Pattern DOMAIN_PATTERN = Pattern.compile(DOMAIN_REGEX);
    private static final String LOCALHOST_REGEX = "^localhost(:\\d{1,5})?$";
    private static final Pattern LOCALHOST_PATTERN = Pattern.compile(LOCALHOST_REGEX);
    private static final String NAME = "name";
    private static final String TOPIC = "topic";

    @Autowired @Lazy
    private ApiLimitService apiLimitService;

    // Returns old instance of the same object that is fetched during validation.
    public D validate(D data, Function<D, TenantId> tenantIdFunction) {
        try {
            if (data == null) {
                throw new DataValidationException("Data object can't be null!");
            }

            ConstraintValidator.validateFields(data);

            TenantId tenantId = tenantIdFunction.apply(data);
            validateDataImpl(tenantId, data);
            D old;
            if (data.getId() == null) {
                validateCreate(tenantId, data);
                old = null;
            } else {
                old = validateUpdate(tenantId, data);
            }
            return old;
        } catch (DataValidationException e) {
            log.error("{} object is invalid: [{}]", data == null ? "Data" : data.getClass().getSimpleName(), e.getMessage());
            throw e;
        }
    }

    protected void validateDataImpl(TenantId tenantId, D data) {
    }

    protected void validateCreate(TenantId tenantId, D data) {
    }

    protected D validateUpdate(TenantId tenantId, D data) {
        return null;
    }

    public void validateDelete(TenantId tenantId, EntityId entityId) {
    }

    public void validateString(String exceptionPrefix, String name) {
        if (StringUtils.isBlank(name)) {
            throw new DataValidationException(exceptionPrefix + " should be specified!");
        }
        if (StringUtils.contains0x00(name)) {
            throw new DataValidationException(exceptionPrefix + " should not contain 0x00 symbol!");
        }
    }

    protected boolean isSameData(D existentData, D actualData) {
        return actualData.getId() != null && existentData.getId().equals(actualData.getId());
    }

    /**
     * Enforces per-tenant uniqueness of an entity name at the application layer. Under Citus the backing
     * {@code <entity>_name_unq_key} unique constraint is dropped (a distributed table cannot enforce a unique
     * constraint that omits the distribution column), so this check is the only guard; in plain PostgreSQL it
     * runs ahead of the same DB constraint and yields an identical message. The check is best-effort
     * (select-then-insert, not atomic across the cluster) but matches the prior behaviour for the common case.
     * It deliberately runs after the UNIQUIFY name-conflict strategy has already renamed the entity, so the
     * UNIQUIFY path still succeeds.
     * <p>Accepted residual: because the read and the subsequent insert are not one atomic step, two concurrent
     * saves of the same name can both pass this check and, under Citus (where the distributed table has no
     * DB-level unique constraint to catch the loser), both land as a duplicate. This narrow race window is
     * accepted.
     *
     * @param nameLookup lookup of an existing entity by tenant id and name; pass the cached service lookup
     *                   (e.g. {@code DeviceService#findDeviceByTenantIdAndName}) so repeated saves don't hit the DB.
     */
    protected <I extends EntityId, T extends ExportableEntity<I> & HasTenantId> void validateNameUniqueness(
            T entity, T old, BiFunction<TenantId, String, T> nameLookup, String errorMessage) {
        if (old != null && entity.getName().equals(old.getName())) {
            return;
        }
        T existing = nameLookup.apply(entity.getTenantId(), entity.getName());
        if (existing != null && !existing.getId().equals(entity.getId())) {
            throw new DataValidationException(errorMessage);
        }
    }

    /**
     * Enforces per-tenant uniqueness of an entity external id at the application layer, replacing the dropped
     * {@code <entity>_external_id_unq_key} constraint under Citus (see {@link #validateNameUniqueness}). All three
     * entity DAOs share the {@link ExportableEntityDao#findByTenantIdAndExternalId} lookup, so the DAO is passed
     * directly.
     */
    protected <I extends EntityId, T extends ExportableEntity<I> & HasTenantId> void validateExternalIdUniqueness(
            T entity, T old, ExportableEntityDao<I, T> dao, String errorMessage) {
        I externalId = entity.getExternalId();
        if (externalId == null) {
            return;
        }
        if (old != null && externalId.equals(old.getExternalId())) {
            return;
        }
        T existing = dao.findByTenantIdAndExternalId(entity.getTenantId().getId(), externalId.getId());
        if (existing != null && !existing.getId().equals(entity.getId())) {
            throw new DataValidationException(errorMessage);
        }
    }

    public static void validateEmail(String email) {
        if (!doValidateEmail(email)) {
            throw new DataValidationException("Invalid email address format '" + email + "'!");
        }
    }

    public static boolean doValidateEmail(String email) {
        if (email == null) {
            return false;
        }

        Matcher emailMatcher = EMAIL_PATTERN.matcher(email);
        return emailMatcher.matches();
    }

    public static void validateLocaleCode(String localeCode) {
        if (!doValidateLocaleCode(localeCode)) {
            throw new DataValidationException("Invalid locale format '" + localeCode + "'!");
        }
    }

    public static void validateCustomTranslationPatch(JsonNode customTranslation) {
        Streams.stream(customTranslation.fieldNames()).forEach(key -> {
            if (key.endsWith(".")) {
                throw new DataValidationException("The key can`t end with '.'");
            }
        });
    }

    public static void validateCustomTranslationKeys(Set<String> defaultLocaleKeys, JsonNode customTranslation) {
        Set<String> customTranslationKeys = JacksonUtil.extractKeys(customTranslation);
        customTranslationKeys.removeAll(defaultLocaleKeys);
        for (String addedKey : customTranslationKeys) {
            for (String defaultLocaleKey : defaultLocaleKeys) {
                if (addedKey.startsWith(defaultLocaleKey + ".")) {
                    throw new DataValidationException("The key [" + addedKey + "] overlaps default key [" + defaultLocaleKey + "]");
                }
            }
        }
    }

    public static boolean doValidateLocaleCode(String localeCode) {
        if (localeCode == null) {
            return false;
        }
        String[] parts = localeCode.split("_");
        try {
```

## 工具调用 · `bash`

调用 ID：`call_00_9qkD2L2QAwQzPkHfGIDx4446`

```text
{
  "description": "Locate JwtTokenFactory and RestController",
  "command": "cd app/deliverable/core/src; grep -rn \"createTokenPair\\|createRefreshJwtToken\\|getAuthority()\" --include=*.java application/src/main/java/com/sconnect/server/service/security/model/token/JwtTokenFactory.java | head -30; echo ---; grep -rln \"class AuthController\\|@RequestMapping(\\\"/api/auth\" application/src/main/java/com/sconnect/server/controller/AuthController.java"
}
```

### 实际结果 · `bash` · `call_00_9qkD2L2QAwQzPkHfGIDx4446`

```text
application/src/main/java/com/sconnect/server/service/security/model/token/JwtTokenFactory.java:75:        if (securityUser.getAuthority() == null) {
application/src/main/java/com/sconnect/server/service/security/model/token/JwtTokenFactory.java:232:    public JwtPair createTokenPair(SecurityUser securityUser) {
---
application/src/main/java/com/sconnect/server/controller/AuthController.java
```

## 工具调用 · `bash`

调用 ID：`call_01_paRNIhII18zv6hvaumNm0156`

```text
{
  "description": "Find role references in security code",
  "command": "cd app/deliverable/core/src; grep -rn \"SIMULATION_ENGINEER\\|CUSTOMER_USER\\|hasAnyAuthority\" --include=*.java common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java application/src/main/java/com/sconnect/server/controller/AuthController.java | head -40; echo ---; grep -rn \"REFRESH_TOKEN\\|PRE_VERIFICATION_TOKEN\" --include=*.java application/src/main/java/com/sconnect/server/service/security/model/token/JwtTokenFactory.java | head -30"
}
```

### 实际结果 · `bash` · `call_01_paRNIhII18zv6hvaumNm0156`

```text
common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java:9:    CUSTOMER_USER(2),
common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java:10:    SIMULATION_ENGINEER(3),
application/src/main/java/com/sconnect/server/controller/AuthController.java:76:    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER', 'SIMULATION_ENGINEER')")
application/src/main/java/com/sconnect/server/controller/AuthController.java:87:    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER', 'SIMULATION_ENGINEER')")
application/src/main/java/com/sconnect/server/controller/AuthController.java:95:    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
---
application/src/main/java/com/sconnect/server/service/security/model/token/JwtTokenFactory.java:131:        if (authority != Authority.PRE_VERIFICATION_TOKEN) {
application/src/main/java/com/sconnect/server/service/security/model/token/JwtTokenFactory.java:153:        String token = setUpToken(securityUser, Collections.singletonList(Authority.REFRESH_TOKEN.name()), jwtSettingsService.getJwtSettings().getRefreshTokenExpTime(), claimsBuilder)
application/src/main/java/com/sconnect/server/service/security/model/token/JwtTokenFactory.java:169:        if (!scopes.get(0).equals(Authority.REFRESH_TOKEN.name())) {
```

## 工具调用 · `read`

调用 ID：`call_00_kxkN0TPXPLRkHtR5wSZn2734`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/security/model/token/JwtTokenFactory.java",
  "offset": 60,
  "limit": 200
}
```

### 实际结果 · `read` · `call_00_kxkN0TPXPLRkHtR5wSZn2734`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/security/model/token/JwtTokenFactory.java</path>
<type>file</type>
<content>
60:     private static final String TENANT_ID = "tenantId";
61:     private static final String CUSTOMER_ID = "customerId";
62:     private static final String SESSION_ID = "sessionId";
63: 
64:     @Lazy
65:     private final JwtSettingsService jwtSettingsService;
66:     private final UserPermissionsService userPermissionsService;
67: 
68:     private volatile JwtParser jwtParser;
69:     private volatile SecretKey secretKey;
70: 
71:     /**
72:      * Factory method for issuing new JWT Tokens.
73:      */
74:     public AccessJwtToken createAccessJwtToken(SecurityUser securityUser) {
75:         if (securityUser.getAuthority() == null) {
76:             throw new IllegalArgumentException("User doesn't have any privileges");
77:         }
78: 
79:         UserPrincipal principal = securityUser.getUserPrincipal();
80: 
81:         ClaimsBuilder claimsBuilder = Jwts.claims().subject(principal.getValue());
82:         JwtBuilder jwtBuilder = setUpToken(securityUser, securityUser.getAuthorities().stream()
83:                 .map(GrantedAuthority::getAuthority).collect(Collectors.toList()), jwtSettingsService.getJwtSettings().getTokenExpirationTime(), claimsBuilder);
84:         jwtBuilder.claim(FIRST_NAME, securityUser.getFirstName())
85:                 .claim(LAST_NAME, securityUser.getLastName())
86:                 .claim(ENABLED, securityUser.isEnabled())
87:                 .claim(IS_PUBLIC, principal.getType() == UserPrincipal.Type.PUBLIC_ID);
88:         if (securityUser.getTenantId() != null) {
89:             jwtBuilder.claim(TENANT_ID, securityUser.getTenantId().getId().toString());
90:         }
91:         if (securityUser.getCustomerId() != null) {
92:             jwtBuilder.claim(CUSTOMER_ID, securityUser.getCustomerId().getId().toString());
93:         }
94: 
95:         String token = jwtBuilder.compact();
96: 
97:         return new AccessJwtToken(token, claimsBuilder.build());
98:     }
99: 
100:     public SecurityUser parseAccessJwtToken(String token) {
101:         Jws<Claims> jwsClaims = parseTokenClaims(token);
102:         Claims claims = jwsClaims.getPayload();
103:         String subject = claims.getSubject();
104:         @SuppressWarnings("unchecked")
105:         List<String> scopes = claims.get(SCOPES, List.class);
106:         if (scopes == null || scopes.isEmpty()) {
107:             throw new IllegalArgumentException("JWT Token doesn't have any scopes");
108:         }
109: 
110:         Authority authority = Authority.parse(scopes.get(0));
111: 
112:         SecurityUser securityUser = new SecurityUser(new UserId(UUID.fromString(claims.get(USER_ID, String.class))));
113:         securityUser.setEmail(subject);
114:         securityUser.setAuthority(authority);
115:         String tenantId = claims.get(TENANT_ID, String.class);
116: 
117:         if (tenantId != null) {
118:             securityUser.setTenantId(TenantId.fromUUID(UUID.fromString(tenantId)));
119:         } else if (authority == Authority.SYS_ADMIN) {
120:             securityUser.setTenantId(TenantId.SYS_TENANT_ID);
121:         }
122:         String customerId = claims.get(CUSTOMER_ID, String.class);
123:         if (customerId != null) {
124:             securityUser.setCustomerId(new CustomerId(UUID.fromString(customerId)));
125:         }
126:         if (claims.get(SESSION_ID, String.class) != null) {
127:             securityUser.setSessionId(claims.get(SESSION_ID, String.class));
128:         }
129: 
130:         boolean isPublic = false;
131:         if (authority != Authority.PRE_VERIFICATION_TOKEN) {
132:             if (authority != Authority.MFA_CONFIGURATION_TOKEN) {
133:                 securityUser.setFirstName(claims.get(FIRST_NAME, String.class));
134:                 securityUser.setLastName(claims.get(LAST_NAME, String.class));
135:                 securityUser.setEnabled(claims.get(ENABLED, Boolean.class));
136:                 isPublic = claims.get(IS_PUBLIC, Boolean.class);
137:             }
138:             try {
139:                 securityUser.setUserPermissions(userPermissionsService.getMergedPermissions(securityUser, isPublic));
140:             } catch (Exception e) {
141:                 throw new BadCredentialsException("Failed to get user permissions", e);
142:             }
143:         }
144:         UserPrincipal principal = new UserPrincipal(isPublic ? UserPrincipal.Type.PUBLIC_ID : UserPrincipal.Type.USER_NAME, subject);
145:         securityUser.setUserPrincipal(principal);
146:         return securityUser;
147:     }
148: 
149:     public JwtToken createRefreshToken(SecurityUser securityUser) {
150:         UserPrincipal principal = securityUser.getUserPrincipal();
151: 
152:         ClaimsBuilder claimsBuilder = Jwts.claims().subject(principal.getValue());
153:         String token = setUpToken(securityUser, Collections.singletonList(Authority.REFRESH_TOKEN.name()), jwtSettingsService.getJwtSettings().getRefreshTokenExpTime(), claimsBuilder)
154:                 .claim(IS_PUBLIC, principal.getType() == UserPrincipal.Type.PUBLIC_ID)
155:                 .id(UUID.randomUUID().toString()).compact();
156: 
157:         return new AccessJwtToken(token, claimsBuilder.build());
158:     }
159: 
160:     public SecurityUser parseRefreshToken(String token) {
161:         Jws<Claims> jwsClaims = parseTokenClaims(token);
162:         Claims claims = jwsClaims.getPayload();
163:         String subject = claims.getSubject();
164:         @SuppressWarnings("unchecked")
165:         List<String> scopes = claims.get(SCOPES, List.class);
166:         if (scopes == null || scopes.isEmpty()) {
167:             throw new IllegalArgumentException("Refresh Token doesn't have any scopes");
168:         }
169:         if (!scopes.get(0).equals(Authority.REFRESH_TOKEN.name())) {
170:             throw new IllegalArgumentException("Invalid Refresh Token scope");
171:         }
172:         boolean isPublic = claims.get(IS_PUBLIC, Boolean.class);
173:         UserPrincipal principal = new UserPrincipal(isPublic ? UserPrincipal.Type.PUBLIC_ID : UserPrincipal.Type.USER_NAME, subject);
174:         SecurityUser securityUser = new SecurityUser(new UserId(UUID.fromString(claims.get(USER_ID, String.class))));
175:         securityUser.setUserPrincipal(principal);
176:         if (claims.get(SESSION_ID, String.class) != null) {
177:             securityUser.setSessionId(claims.get(SESSION_ID, String.class));
178:         }
179:         return securityUser;
180:     }
181: 
182:     public JwtToken createMfaToken(SecurityUser user, Authority scope, Integer expirationTime) {
183:         ClaimsBuilder claimsBuilder = Jwts.claims().subject(user.getEmail());
184:         JwtBuilder jwtBuilder = setUpToken(user, Collections.singletonList(scope.name()), expirationTime, claimsBuilder)
185:                 .claim(TENANT_ID, user.getTenantId().toString());
186:         if (user.getCustomerId() != null) {
187:             jwtBuilder.claim(CUSTOMER_ID, user.getCustomerId().toString());
188:         }
189:         return new AccessJwtToken(jwtBuilder.compact(), claimsBuilder.build());
190:     }
191: 
192:     public void reload() {
193:         getSecretKey(true);
194:         getJwtParser(true);
195:     }
196: 
197:     private JwtBuilder setUpToken(SecurityUser securityUser, List<String> scopes, long expirationTime, ClaimsBuilder claimsBuilder) {
198:         if (StringUtils.isBlank(securityUser.getEmail())) {
199:             throw new IllegalArgumentException("Cannot create JWT Token without username/email");
200:         }
201: 
202:         claimsBuilder
203:                 .add(USER_ID, securityUser.getId().getId().toString())
204:                 .add(SCOPES, scopes);
205:         if (securityUser.getSessionId() != null) {
206:             claimsBuilder.add(SESSION_ID, securityUser.getSessionId());
207:         }
208: 
209:         ZonedDateTime currentTime = ZonedDateTime.now();
210: 
211:         claimsBuilder.expiration(Date.from(currentTime.plusSeconds(expirationTime).toInstant())); // need for getting exp time in generate report
212: 
213:         return Jwts.builder()
214:                 .claims(claimsBuilder.build())
215:                 .issuer(jwtSettingsService.getJwtSettings().getTokenIssuer())
216:                 .issuedAt(Date.from(currentTime.toInstant()))
217:                 .signWith(getSecretKey(false), Jwts.SIG.HS512);
218:     }
219: 
220:     public Jws<Claims> parseTokenClaims(String token) {
221:         try {
222:             return getJwtParser(false).parseSignedClaims(token);
223:         } catch (UnsupportedJwtException | MalformedJwtException | IllegalArgumentException ex) {
224:             log.debug("Invalid JWT Token", ex);
225:             throw new BadCredentialsException("Invalid JWT token: ", ex);
226:         } catch (SignatureException | ExpiredJwtException expiredEx) {
227:             log.debug("JWT Token is expired", expiredEx);
228:             throw new JwtExpiredTokenException(token, "JWT Token expired", expiredEx);
229:         }
230:     }
231: 
232:     public JwtPair createTokenPair(SecurityUser securityUser) {
233:         securityUser.setSessionId(UUID.randomUUID().toString());
234:         JwtToken accessToken = createAccessJwtToken(securityUser);
235:         JwtToken refreshToken = createRefreshToken(securityUser);
236:         return new JwtPair(accessToken.token(), refreshToken.token());
237:     }
238: 
239:     private SecretKey getSecretKey(boolean forceReload) {
240:         if (secretKey == null || forceReload) {
241:             synchronized (this) {
242:                 if (secretKey == null || forceReload) {
243:                     byte[] decodedToken = Base64.getDecoder().decode(jwtSettingsService.getJwtSettings().getTokenSigningKey());
244:                     secretKey = new SecretKeySpec(decodedToken, "HmacSHA512");
245:                 }
246:             }
247:         }
248:         return secretKey;
249:     }
250: 
251:     private JwtParser getJwtParser(boolean forceReload) {
252:         if (jwtParser == null || forceReload) {
253:             synchronized (this) {
254:                 if (jwtParser == null || forceReload) {
255:                     jwtParser = Jwts.parser()
256:                             .verifyWith(Keys.hmacShaKeyFor(Base64.getDecoder().decode(jwtSettingsService.getJwtSettings().getTokenSigningKey())))
257:                             .build();
258:                 }
259:             }

(Showing lines 60-259 of 263. Use offset=260 to continue.)
</content>
```

## 工具调用 · `bash`

调用 ID：`call_01_TIuNoe4AE8D4yfJs8IOK9136`

```text
{
  "description": "Read AuthController beginning",
  "command": "sed -n '1,140p' app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java"
}
```

### 实际结果 · `bash` · `call_01_TIuNoe4AE8D4yfJs8IOK9136`

```text
// SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
// SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
// SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
package com.sconnect.server.controller;

import io.swagger.v3.oas.annotations.Parameter;
import jakarta.servlet.http.HttpServletRequest;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import com.sconnect.rule.engine.api.MailService;
import com.sconnect.server.cache.limits.RateLimitService;
import com.sconnect.server.common.data.User;
import com.sconnect.server.common.data.audit.ActionType;
import com.sconnect.server.common.data.exception.SconnectErrorCode;
import com.sconnect.server.common.data.exception.SconnectException;
import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.common.data.limit.LimitedApi;
import com.sconnect.server.common.data.permission.Operation;
import com.sconnect.server.common.data.permission.Resource;
import com.sconnect.server.common.data.security.Authority;
import com.sconnect.server.common.data.security.UserCredentials;
import com.sconnect.server.common.data.security.event.UserCredentialsInvalidationEvent;
import com.sconnect.server.common.data.security.event.UserSessionInvalidationEvent;
import com.sconnect.server.common.data.security.model.JwtPair;
import com.sconnect.server.common.data.security.model.SecuritySettings;
import com.sconnect.server.common.data.security.model.UserPasswordPolicy;
import com.sconnect.server.config.annotations.ApiOperation;
import com.sconnect.server.dao.exception.IncorrectParameterException;
import com.sconnect.server.dao.settings.SecuritySettingsService;
import com.sconnect.server.queue.util.ScCoreComponent;
import com.sconnect.server.service.security.auth.mfa.TwoFactorAuthService;
import com.sconnect.server.service.security.auth.rest.RestAuthenticationDetails;
import com.sconnect.server.service.security.auth.rest.RestAwareAuthenticationSuccessHandler;
import com.sconnect.server.service.security.model.ActivateUserRequest;
import com.sconnect.server.service.security.model.ChangePasswordRequest;
import com.sconnect.server.service.security.model.ResetPasswordEmailRequest;
import com.sconnect.server.service.security.model.ResetPasswordRequest;
import com.sconnect.server.service.security.model.SecurityUser;
import com.sconnect.server.service.security.model.UserPrincipal;
import com.sconnect.server.service.security.model.token.JwtTokenFactory;
import com.sconnect.server.service.security.system.SystemSecurityService;

@RestController
@ScCoreComponent
@RequestMapping("/api")
@Slf4j
@RequiredArgsConstructor
public class AuthController extends BaseController {

    @Value("${server.rest.rate_limits.reset_password_per_user:5:3600}")
    private String defaultLimitsConfiguration;
    private final BCryptPasswordEncoder passwordEncoder;
    private final JwtTokenFactory tokenFactory;
    private final MailService mailService;
    private final SystemSecurityService systemSecurityService;
    private final SecuritySettingsService securitySettingsService;
    private final RateLimitService rateLimitService;
    private final ApplicationEventPublisher eventPublisher;
    private final TwoFactorAuthService twoFactorAuthService;
    private final RestAwareAuthenticationSuccessHandler authenticationSuccessHandler;

    @ApiOperation(value = "Get current User (getUser)",
            notes = "Get the information about the User which credentials are used to perform this REST API call.")
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER', 'SIMULATION_ENGINEER')")
    @GetMapping(value = "/auth/user")
    public User getUser() throws SconnectException {
        SecurityUser securityUser = getCurrentUser();
        User user = userService.findUserById(securityUser.getTenantId(), securityUser.getId());
        checkDashboardInfo(user.getAdditionalInfo());
        return user;
    }

    @ApiOperation(value = "Logout (logout)",
            notes = "Special API call to record the 'logout' of the user to the Audit Logs. Since platform uses [JWT](https://jwt.io/), the actual logout is the procedure of clearing the [JWT](https://jwt.io/) token on the client side. ")
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER', 'SIMULATION_ENGINEER')")
    @PostMapping(value = "/auth/logout")
    public void logout(HttpServletRequest request) throws SconnectException {
        logLogoutAction(request);
    }

    @ApiOperation(value = "Change password for current User (changePassword)",
            notes = "Change the password for the User which credentials are used to perform this REST API call. Be aware that previously generated [JWT](https://jwt.io/) tokens will be still valid until they expire.")
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @PostMapping(value = "/auth/changePassword")
    public JwtPair changePassword(@Parameter(description = "Change Password Request")
                                  @RequestBody ChangePasswordRequest changePasswordRequest) throws SconnectException {
        accessControlService.checkPermission(getCurrentUser(), Resource.PROFILE, Operation.WRITE);
        String currentPassword = changePasswordRequest.getCurrentPassword();
        String newPassword = changePasswordRequest.getNewPassword();
        SecurityUser securityUser = getCurrentUser();
        UserCredentials userCredentials = userService.findUserCredentialsByUserId(TenantId.SYS_TENANT_ID, securityUser.getId());
        if (!passwordEncoder.matches(currentPassword, userCredentials.getPassword())) {
            throw new SconnectException("Current password doesn't match!", SconnectErrorCode.BAD_REQUEST_PARAMS);
        }
        systemSecurityService.validatePassword(newPassword, userCredentials);
        if (passwordEncoder.matches(newPassword, userCredentials.getPassword())) {
            throw new SconnectException("New password should be different from existing!", SconnectErrorCode.BAD_REQUEST_PARAMS);
        }
        userCredentials.setPassword(passwordEncoder.encode(newPassword));
        userService.replaceUserCredentials(securityUser.getTenantId(), userCredentials);

        eventPublisher.publishEvent(new UserCredentialsInvalidationEvent(securityUser.getId()));
        return tokenFactory.createTokenPair(securityUser);
    }

    @ApiOperation(value = "Get the current User password policy (getUserPasswordPolicy)",
            notes = "API call to get the password policy for the password validation form(s).")
    @GetMapping(value = "/noauth/userPasswordPolicy")
    public UserPasswordPolicy getUserPasswordPolicy() throws SconnectException {
        SecuritySettings securitySettings = checkNotNull(securitySettingsService.getSecuritySettings());
        return securitySettings.getPasswordPolicy();
    }

    @ApiOperation(value = "Check Activate User Token (checkActivateToken)",
            notes = "Checks the activation token and forwards user to 'Create Password' page. " +
                    "If token is valid, returns '303 See Other' (redirect) response code with the correct address of 'Create Password' page and same 'activateToken' specified in the URL parameters. " +
                    "If token is not valid, returns '409 Conflict'. " +
                    "If token is expired, redirects to error page.")
    @GetMapping(value = "/noauth/activate")
    public ResponseEntity<?> checkActivateToken(
            @Parameter(description = "The activate token string.")
            @RequestParam(value = "activateToken") String activateToken) {
        UserCredentials userCredentials = userService.findUserCredentialsByActivateToken(TenantId.SYS_TENANT_ID, activateToken);
        if (userCredentials == null) {
            return response(HttpStatus.CONFLICT);
        } else if (userCredentials.isActivationTokenExpired()) {
            return redirectTo("/activationLinkExpired");
        }
```

## 工具调用 · `bash`

调用 ID：`call_02_wYBgDmICb7Ce944FdJoI2276`

```text
{
  "description": "Read backend sprint1 doc",
  "command": "sed -n '1,160p' docs/backend-sprint1.md"
}
```

### 实际结果 · `bash` · `call_02_wYBgDmICb7Ce944FdJoI2276`

````text
# Sprint 1 后端接口与账号说明

本文记录同学 2 在 Sprint 1 实现的固定算例运行接口、角色权限和内部仿真调用。权限矩阵、错误响应体及字段仍属于本地候选约定，最终以组长确认的 G0 为准；同学 1 的临时内部契约为 `POST /simulate`、只接受 `caseId`、以 HTTP 422 表示未收敛。

## 角色与租户边界

| 操作 | SYS_ADMIN | 本租户 TENANT_ADMIN | CUSTOMER_USER | SIMULATION_ENGINEER |
|---|---:|---:|---:|---:|
| 创建并激活仿真工程师 | 否 | 是 | 否 | 否 |
| 调用固定算例 | 否 | 否 | 否 | 是 |
| 使用自己的会话读取 `/api/auth/user`、注销 | 不适用 | 是 | 是 | 是 |
| 读取运行历史 | 第二阶段定义 | 第二阶段定义 | 第二阶段定义 | 第二阶段定义 |

当前候选方案是租户管理员只为本租户创建工程师，系统管理员、其他租户管理员、普通客户及工程师本人不能分配该角色。工程师必须绑定有效租户且不能绑定客户。用户、租户和角色从已验签的令牌恢复，运行请求中的 `userId`、`tenantId` 等伪造字段一律拒绝。若 G0 决定允许系统管理员创建工程师，应修改 `UserController` 的明确策略检查并补充真实登录回归。

## 准备工程师账号

以下步骤使用已有用户控制器和激活流程，不直接写数据库：

1. 租户管理员调用 `POST /api/auth/login` 取得访问令牌。
2. 调用 `POST /api/user?sendActivationMail=false`。不要提交 `id`、`tenantId` 或客户编号；租户由服务端从登录身份取得。

   ```json
   {
     "email": "simulation-engineer@example.invalid",
     "authority": "SIMULATION_ENGINEER"
   }
   ```

3. 使用返回的用户 ID 调用 `GET /api/user/{userId}/activationLink`。响应含有一次性激活令牌，只通过受控渠道交给账号使用者，不写入公开记录。
4. 调用 `POST /api/noauth/activate?sendActivationMail=false`，提交激活令牌和符合当前密码策略的新密码。
5. 调用 `POST /api/auth/login`，确认 `/api/auth/user` 返回的 `authority` 为 `SIMULATION_ENGINEER` 后使用令牌运行算例。

2026-12-15 的隔离实例验收实际完成了租户管理员创建、激活链接、密码激活、密码登录和令牌调用。生成的测试密码只在权限为 `0600` 的临时文件中使用，穷尽验收后已删除；数据库账号为随机生成的测试数据。

## 页面到 core

`POST /api/simulation/run`，使用 `Content-Type: application/json` 和 `X-Authorization: Bearer <access-token>`。身份信息只取认证上下文。

请求可以省略默认输入，也可以显式提交唯一支持的算例：

```json
{}
```

```json
{"caseId":"two-bus-20kv-v1"}
```

请求对象只允许上述字段。数组、标量、空请求体、无效 JSON、错误类型、未知算例、`loadMultiplier`、`tenantId`、`userId` 及其他额外字段均在调用 S1 前拒绝。当前固定算例同步执行一次，不自动重试。

成功响应只投影公开结果，不转发下游诊断字段：

```json
{
  "caseId": "two-bus-20kv-v1",
  "converged": true,
  "buses": [
    {"id": "BUS-SLACK", "voltagePu": 1.0},
    {"id": "BUS-LOAD", "voltagePu": 0.9991989968543008}
  ],
  "lines": [
    {"id": "LINE-1", "loadingPercent": 30.16272930776498}
  ]
}
```

节点电压单位为标幺值 p.u.，线路负载率单位为百分比 %。接口保留计算数值，显示精度由页面决定。数值验收以同学 1 的 `reference.py` 独立解析结果为基准，绝对容差为电压 `1e-8 p.u.`、负载率 `1e-5` 个百分点。

| HTTP | 域名错误码 | 含义 |
|---:|---|---|
| 400 | `INVALID_INPUT` | JSON 是对象，但不满足唯一支持算例的字段、类型或取值要求 |
| 401 | `AUTHENTICATION` | 未携带、格式错误、签名篡改或过期的令牌 |
| 403 | `PERMISSION_DENIED` | 角色无运行权限，或令牌缺少有效租户 |
| 415 | 平台通用错误体 | 请求不是 JSON 内容类型 |
| 422 | `NOT_CONVERGED` | S1 返回 422，或 S1 成功响应明确报告 `converged=false` |
| 502 | `SIMULATION_UNAVAILABLE` | 下游不可达、返回非 200/422 或连接读写失败 |
| 502 | `INVALID_SIMULATION_RESULT` | 下游 200 响应不是约定 JSON，标识不符，或数值不是有限数 |
| 503 | `SIMULATION_INTERRUPTED` | 等待计算时线程被中断 |
| 504 | `SIMULATION_TIMEOUT` | 超过内部请求超时 |

控制器产生的错误体为精简的 `{"code":"..."}`。认证过滤器、Spring 消息解析及内容类型检查产生的 400/401/403/415 使用工程既有 `SconnectErrorResponse`，包含 `status`、`message`、数值型 `errorCode` 和时间戳。页面应优先按 HTTP 状态处理，并兼容这两种错误体；是否统一封装留给 G0 确认。任何错误体都不包含内部地址、凭证、下游正文或异常栈。

## core 到仿真服务

固定算例边界见同学 1 的 `productservices/simulation/README.md`。core 向配置的端点发送 HTTP POST，正文为 `{"caseId":"two-bus-20kv-v1"}`，Content-Type 为 JSON。该正文由 core 的已校验固定算例生成，不是页面原文转发。

| 配置键 | 环境变量 | 默认值 | 说明 |
|---|---|---:|---|
| `simulation.endpoint` | `SIMULATION_ENDPOINT` | `http://simulation:8080/simulate` | 仅部署配置，不接受页面输入 |
| `simulation.connect-timeout-ms` | `SIMULATION_CONNECT_TIMEOUT_MS` | `2000` | TCP 连接超时 |
| `simulation.request-timeout-ms` | `SIMULATION_REQUEST_TIMEOUT_MS` | `5000` | 完整内部请求超时 |

部署时 core 与 S1 位于同一受限内部网络，页面只访问 core。自托管验收不设置此类环境变量时，应显式传入 `--install.data_dir=<已修复的构建数据目录>`，或在常规 ASCII 仓库根目录启动；否则创建租户时可能在加载默认规则链前因无法推断安装资源目录而返回 500。该资源目录问题与仿真权限无关。

## 当前边界

- 此版本只支持 `two-bus-20kv-v1`；负载倍率、结果对照、历史写入、分页与跨用户查询属于 Sprint 2。
- 工程全局请求大小限制为 `/api/**` 16 MiB。S1 对自己收到的规范请求限制为 4096 字节；core 尚未设置更小的端点专属字节上限，后续安全测试应评估并收紧。
- 工程师当前的最小权限用于登录、读取自身身份、注销和运行固定算例。页面真实接入与视觉错误展示由同学 3 的集成任务完成。
- 实现与验收尚未提交或推送；公开说明不包含测试账号的邮箱、密码或令牌。
````

## 工具调用 · `bash`

调用 ID：`call_00_VAUqkehaFL5JjjRIhLTD2540`

```text
{
  "description": "Find role lists missing new role",
  "command": "cd app/deliverable/core/src; grep -rn \"CUSTOMER_USER\" --include=*.java application/src/main/java common/data/src/main/java dao/src/main/java | grep -v \"hasAnyAuthority\\|@PreAuthorize\\|import \\|Authority\\.CUSTOMER_USER\" | head -60"
}
```

### 实际结果 · `bash` · `call_00_VAUqkehaFL5JjjRIhLTD2540`

```text
application/src/main/java/com/sconnect/server/controller/NotificationTargetController.java:84:                    "`USER_LIST`, `CUSTOMER_USERS`, `USER_GROUP_LIST`, `TENANT_ADMINISTRATORS`, `USER_ROLE`, `ALL_USERS`, " +
application/src/main/java/com/sconnect/server/controller/NotificationTargetController.java:95:                    "      \"type\": \"CUSTOMER_USERS\",\n" +
application/src/main/java/com/sconnect/server/controller/NotificationTargetController.java:256:            case CUSTOMER_USERS:
application/src/main/java/com/sconnect/server/controller/DashboardController.java:567:                    "If 'homeDashboardId' parameter is not set on the User level and the User has authority 'CUSTOMER_USER', check the same parameter for the corresponding Customer. " +
application/src/main/java/com/sconnect/server/controller/DashboardController.java:612:                    "If 'homeDashboardId' parameter is not set on the User level and the User has authority 'CUSTOMER_USER', check the same parameter for the corresponding Customer. " +
application/src/main/java/com/sconnect/server/controller/BlobEntityController.java:167:        } else { //CUSTOMER_USER
application/src/main/java/com/sconnect/server/controller/ControllerConstants.java:87:    protected static final String TENANT_OR_CUSTOMER_AUTHORITY_PARAGRAPH = "\n\nAvailable for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.";
application/src/main/java/com/sconnect/server/controller/ControllerConstants.java:88:    protected static final String CUSTOMER_AUTHORITY_PARAGRAPH = "\n\nAvailable for users with 'CUSTOMER_USER' authority.";
application/src/main/java/com/sconnect/server/controller/ControllerConstants.java:89:    protected static final String SYSTEM_OR_TENANT_OR_CUSTOMER_AUTHORITY_PARAGRAPH = "\n\nAvailable for users with 'SYS_ADMIN' or 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.";
application/src/main/java/com/sconnect/server/controller/UserController.java:139:                    "If the user has the authority of 'CUSTOMER_USER', the server checks that the requested user is owned by the same customer.\n\n" + RBAC_READ_CHECK)
application/src/main/java/com/sconnect/server/controller/UserController.java:156:                    "If the user has the authority of 'CUSTOMER_USER', the server checks that the requested user is owned by the same customer.\n\n" + RBAC_READ_CHECK)
application/src/main/java/com/sconnect/server/controller/UserController.java:449:            notes = "Returns a page of users for the current tenant with authority 'CUSTOMER_USER'. "
application/src/main/java/com/sconnect/server/service/install/update/DefaultDataUpdateService.java:512:                                    entityGroupService.findEntityGroupByTypeAndName(customer.getTenantId(), customer.getId(), EntityType.USER, EntityGroup.GROUP_CUSTOMER_USERS_NAME);
application/src/main/java/com/sconnect/server/service/security/AccessValidator.java:117:    public static final String CUSTOMER_USER_IS_NOT_ALLOWED_TO_PERFORM_THIS_OPERATION = "Customer user is not allowed to perform this operation!";
application/src/main/java/com/sconnect/server/service/security/AccessValidator.java:467:            callback.onSuccess(ValidationResult.accessDenied(CUSTOMER_USER_IS_NOT_ALLOWED_TO_PERFORM_THIS_OPERATION));
application/src/main/java/com/sconnect/server/service/security/AccessValidator.java:487:            callback.onSuccess(ValidationResult.accessDenied(CUSTOMER_USER_IS_NOT_ALLOWED_TO_PERFORM_THIS_OPERATION));
application/src/main/java/com/sconnect/server/service/security/AccessValidator.java:532:            callback.onSuccess(ValidationResult.accessDenied(CUSTOMER_USER_IS_NOT_ALLOWED_TO_PERFORM_THIS_OPERATION));
application/src/main/java/com/sconnect/server/service/security/AccessValidator.java:554:            callback.onSuccess(ValidationResult.accessDenied(CUSTOMER_USER_IS_NOT_ALLOWED_TO_PERFORM_THIS_OPERATION));
application/src/main/java/com/sconnect/server/service/security/AccessValidator.java:584:            callback.onSuccess(ValidationResult.accessDenied(CUSTOMER_USER_IS_NOT_ALLOWED_TO_PERFORM_THIS_OPERATION));
application/src/main/java/com/sconnect/server/service/trendz/DefaultTrendzSyncService.java:375:        // TENANT_ADMIN + CUSTOMER_USER permissions (same for both)
application/src/main/java/com/sconnect/server/service/sync/ie/exporting/impl/NotificationTargetExportService.java:35:                case CUSTOMER_USERS:
application/src/main/java/com/sconnect/server/service/sync/ie/importing/impl/NotificationTargetImportService.java:55:                case CUSTOMER_USERS:
common/data/src/main/java/com/sconnect/server/common/data/role/Role.java:36:    public static final String ROLE_CUSTOMER_USER_NAME = "Customer User";
common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java:9:    CUSTOMER_USER(2),
common/data/src/main/java/com/sconnect/server/common/data/group/EntityGroup.java:54:    public static final String GROUP_CUSTOMER_USERS_NAME = "Customer Users";
common/data/src/main/java/com/sconnect/server/common/data/notification/targets/platform/CustomerUsersFilter.java:20:        return UsersFilterType.CUSTOMER_USERS;
common/data/src/main/java/com/sconnect/server/common/data/notification/targets/platform/UsersFilter.java:18:                @DiscriminatorMapping(value = "CUSTOMER_USERS", schema = CustomerUsersFilter.class),
common/data/src/main/java/com/sconnect/server/common/data/notification/targets/platform/UsersFilter.java:34:        @Type(value = CustomerUsersFilter.class, name = "CUSTOMER_USERS"),
common/data/src/main/java/com/sconnect/server/common/data/notification/targets/platform/UsersFilterType.java:17:    CUSTOMER_USERS,
common/data/src/main/java/com/sconnect/server/common/data/User.java:143:    @Schema(requiredMode = Schema.RequiredMode.REQUIRED, description = "Authority", example = "SYS_ADMIN, TENANT_ADMIN or CUSTOMER_USER")
common/data/src/main/java/com/sconnect/server/common/data/permission/AuthorityPermissionsInfo.java:16:    @Schema(description = "Map of permissions per authority level. Each authority (SYS_ADMIN, TENANT_ADMIN, CUSTOMER_USER) " +
common/data/src/main/java/com/sconnect/server/common/data/permission/AuthorityPermissionsInfo.java:20:            "\"CUSTOMER_USER\": {\"DEVICE\": [\"READ\"]}}",
common/data/src/main/java/com/sconnect/server/common/data/permission/AuthorityPermissionsInfo.java:22:                    "\"CUSTOMER_USER\": {\"DEVICE\": [\"READ\"], \"ALARM\": [\"READ\"]}}")
common/data/src/main/java/com/sconnect/server/common/data/pat/ApiKeyInfo.java:60:            "For internal API keys: specify permissions for all authorities (SYS_ADMIN, TENANT_ADMIN, CUSTOMER_USER). " +
dao/src/main/java/com/sconnect/server/dao/role/RoleServiceImpl.java:234:        return findOrCreateRole(tenantId, customerId, RoleType.GENERIC, Role.ROLE_CUSTOMER_USER_NAME,
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:366:                EntityGroup.GROUP_CUSTOMER_USERS_NAME, "Autogenerated Customer Users group with read-only permissions.");
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:722:            case CUSTOMER_USERS -> {
dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java:108:            case CUSTOMER_USER:
```

## 工具调用 · `bash`

调用 ID：`call_01_XtnCtQhn5e6A8tQgaCC59227`

```text
{
  "description": "Find role checks in security service",
  "command": "cd app/deliverable/core/src; grep -rn \"Authority\\.\\|getAuthority()\" --include=*.java application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java 2>/dev/null | head; ls application/src/main/java/com/sconnect/server/service/security/permission/"
}
```

### 实际结果 · `bash` · `call_01_XtnCtQhn5e6A8tQgaCC59227`

```text
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java:102:        if (Authority.SYS_ADMIN.equals(user.getAuthority())) {
AbstractPermissions.java
AccessControlService.java
CustomerUserPermissions.java
DefaultAccessControlService.java
DefaultOwnersCacheService.java
DefaultUserPermissionsService.java
MfaConfigurationPermissions.java
OwnersCacheService.java
PermissionChecker.java
Permissions.java
SysAdminPermissions.java
TenantAdminPermissions.java
UserPermissionsService.java
```

## 工具调用 · `bash`

调用 ID：`call_00_sKOnRUqhg4XIpICDEaeM4244`

```text
{
  "description": "Read permissions service role mapping",
  "command": "cd app/deliverable/core/src; sed -n '60,190p' application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java"
}
```

### 实际结果 · `bash` · `call_00_sKOnRUqhg4XIpICDEaeM4244`

```text
        Map<Resource, Set<Operation>> sysAdminGenericPermissions = new HashMap<>();
        sysAdminGenericPermissions.put(Resource.PROFILE, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.ADMIN_SETTINGS, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.DASHBOARD, Set.of(Operation.READ));
        sysAdminGenericPermissions.put(Resource.ALARM, Set.of(Operation.READ));
        sysAdminGenericPermissions.put(Resource.TENANT, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.TENANT_PROFILE, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.RULE_CHAIN, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.USER, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.WIDGETS_BUNDLE, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.WIDGET_TYPE, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.WHITE_LABELING, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.SC_RESOURCE, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.NOTIFICATION, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.DOMAIN, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.OAUTH2_CLIENT, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.OAUTH2_CONFIGURATION_TEMPLATE, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.CUSTOM_MENU, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.MOBILE_APP, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.MOBILE_APP_BUNDLE, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.MOBILE_APP_SETTINGS, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.SECRET, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.API_KEY, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.QUEUE, Set.of(Operation.ALL));
        sysAdminGenericPermissions.put(Resource.AUDIT_LOG, Set.of(Operation.READ));
        sysAdminPermissions = new MergedUserPermissions(sysAdminGenericPermissions, new HashMap<>());
    }

    @Autowired
    private EntityGroupService entityGroupService;

    @Autowired
    private GroupPermissionService groupPermissionService;

    @Autowired
    private RoleService roleService;

    @Autowired
    private DbCallbackExecutorService dbCallbackExecutorService;

    @Override
    public MergedUserPermissions getMergedPermissions(User user, boolean isPublic) throws SconnectException {
        if (Authority.SYS_ADMIN.equals(user.getAuthority())) {
            return sysAdminPermissions;
        }
        MergedUserPermissions result = getMergedPermissionsFromCache(user.getTenantId(), user.getCustomerId(), user.getId());
        if (result == null) {
            ListenableFuture<List<EntityGroupId>> groups;
            if (isPublic) {
                ListenableFuture<Optional<EntityGroup>> publicUserGroup = entityGroupService.findPublicUserGroupAsync(user.getTenantId(), user.getCustomerId());
                groups = Futures.transform(publicUserGroup, groupOptional -> groupOptional.map(entityGroup -> Collections.singletonList(entityGroup.getId())).orElse(Collections.emptyList()), MoreExecutors.directExecutor());
            } else {
                groups = entityGroupService.findEntityGroupsForEntityAsync(user.getTenantId(), user.getId());
            }
            ListenableFuture<List<GroupPermission>> permissions = Futures.transformAsync(groups, toGroupPermissionsList(user.getTenantId()), dbCallbackExecutorService);
            try {
                result = Futures.transform(permissions, groupPermissions -> toMergedUserPermissions(user.getTenantId(), groupPermissions), dbCallbackExecutorService).get();
            } catch (InterruptedException | ExecutionException e) {
                throw new SconnectException(e, SconnectErrorCode.GENERAL);
            }
            putMergedPermissionsToCache(user.getTenantId(), user.getCustomerId(), user.getId(), result);
        }
        return result;
    }

    @Override
    public void onRoleUpdated(Role role) throws SconnectException {
        PageData<GroupPermission> groupPermissions =
                groupPermissionService.findGroupPermissionByTenantIdAndRoleId(role.getTenantId(), role.getId(), new PageLink(Integer.MAX_VALUE));
        Set<EntityGroupId> uniqueUserGroups = new HashSet<>();
        for (GroupPermission gpe : groupPermissions.getData()) {
            uniqueUserGroups.add(gpe.getUserGroupId());
        }
        evictCacheForUserGroups(role.getTenantId(), uniqueUserGroups, false);
    }

    @Override
    public void onGroupPermissionUpdated(GroupPermission groupPermission) throws SconnectException {
        evictCacheForUserGroups(groupPermission.getTenantId(), Collections.singleton(groupPermission.getUserGroupId()), groupPermission.isPublic());
    }

    @Override
    public void onGroupPermissionDeleted(GroupPermission groupPermission) throws SconnectException {
        evictCacheForUserGroups(groupPermission.getTenantId(), Collections.singleton(groupPermission.getUserGroupId()), groupPermission.isPublic());
    }

    @Override
    public void onUserUpdatedOrRemoved(User user) {
        evictMergedPermissionsToCache(user.getTenantId(), user.getCustomerId(), user.getId());
    }

    private void evictCacheForUserGroups(TenantId tenantId, Set<EntityGroupId> uniqueUserGroups, boolean isPublic) throws SconnectException {
        Map<EntityId, Set<EntityId>> usersByOwnerMap = new HashMap<>();
        for (EntityGroupId userGroupId : uniqueUserGroups) {
            EntityGroup userGroup = entityGroupService.findEntityGroupById(tenantId, userGroupId);
            try {
                List<EntityId> entityIds;
                if (isPublic) {
                    entityIds = Collections.singletonList(new UserId(EntityId.NULL_UUID));
                } else {
                    entityIds = entityGroupService.findAllEntityIdsAsync(tenantId, userGroupId, new PageLink(Integer.MAX_VALUE)).get();
                }
                usersByOwnerMap.computeIfAbsent(userGroup.getOwnerId(), ownerId -> new HashSet<>()).addAll(entityIds);
            } catch (InterruptedException | ExecutionException e) {
                throw new SconnectException(e, SconnectErrorCode.GENERAL);
            }
        }
        usersByOwnerMap.forEach((ownerId, userIds) ->
                userIds.forEach(userId -> evictMergedPermissionsToCache(tenantId,
                        EntityType.CUSTOMER.equals(ownerId.getEntityType()) ? new CustomerId(ownerId.getId()) : new CustomerId(CustomerId.NULL_UUID), userId)));
    }

    private MergedUserPermissions getMergedPermissionsFromCache(TenantId tenantId, CustomerId customerId, UserId userId) {
        var cacheValueWrapper = cache.get(new UserPermissionCacheKey(tenantId, customerId, userId));
        if (cacheValueWrapper == null) {
            log.debug("[{}][{}][{}] Not user permissions in cache", tenantId, customerId, userId);
            return null;
        }
        return cacheValueWrapper.get();
    }

    private void putMergedPermissionsToCache(TenantId tenantId, CustomerId customerId, UserId userId, MergedUserPermissions permissions) {
        log.debug("[{}][{}][{}] Pushing user permissions to cache: {}", tenantId, customerId, userId, permissions);
        cache.put(new UserPermissionCacheKey(tenantId, customerId, userId), permissions);
    }

    private void evictMergedPermissionsToCache(TenantId tenantId, CustomerId customerId, EntityId userId) {
        log.debug("[{}][{}][{}] Evict user permissions to cache", tenantId, customerId, userId);
        cache.evict(new UserPermissionCacheKey(tenantId, customerId, userId));
    }
```

## 工具调用 · `bash`

调用 ID：`call_01_nALlIH5S3Z5NkMYJOubb9956`

```text
{
  "description": "Find security config and exception handling",
  "command": "cd app/deliverable/core/src; grep -rn \"AccessDeniedException\\|SconnectErrorCode.PERMISSION_DENIED\\|PERMISSION_DENIED\" --include=*.java application/src/main/java/com/sconnect/server/controller/ControllerConstants.java application/src/main/java/com/sconnect/server/controller/BaseController.java application/src/main/java/com/sconnect/server/exception/*.java application/src/main/java/com/sconnect/server/config/*.java 2>/dev/null | head -20; echo ---; grep -rln \"SecurityFilterChain\\|EnableMethodSecurity\\|EnableWebSecurity\" --include=*.java application/src/main/java | head"
}
```

### 实际结果 · `bash` · `call_01_nALlIH5S3Z5NkMYJOubb9956`

```text
application/src/main/java/com/sconnect/server/controller/BaseController.java:944:            throw new SconnectException("You aren't authorized to perform this operation for the chosen user!", SconnectErrorCode.PERMISSION_DENIED);
application/src/main/java/com/sconnect/server/controller/BaseController.java:1269:                SconnectErrorCode.PERMISSION_DENIED);
application/src/main/java/com/sconnect/server/controller/BaseController.java:1299:                        SconnectErrorCode.PERMISSION_DENIED);
application/src/main/java/com/sconnect/server/exception/AccessDeniedException.java:12:public class AccessDeniedException extends ValidationException implements ToErrorResponseEntity {
application/src/main/java/com/sconnect/server/exception/AccessDeniedException.java:14:    public AccessDeniedException(String message) {
application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java:23:import org.springframework.security.access.AccessDeniedException;
application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java:66:        statusToErrorCodeMap.put(HttpStatus.FORBIDDEN, SconnectErrorCode.PERMISSION_DENIED);
application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java:83:        errorCodeToStatusMap.put(SconnectErrorCode.PERMISSION_DENIED, HttpStatus.FORBIDDEN);
application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java:115:    @ExceptionHandler(AccessDeniedException.class)
application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java:117:                       AccessDeniedException accessDeniedException) throws IOException,
application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java:124:                            SconnectErrorCode.PERMISSION_DENIED, HttpStatus.FORBIDDEN));
application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java:153:                } else if (exception instanceof AccessDeniedException) {
application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java:154:                    handleAccessDeniedException(response);
application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java:252:    private void handleAccessDeniedException(HttpServletResponse response) throws IOException {
application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java:256:                        SconnectErrorCode.PERMISSION_DENIED, HttpStatus.FORBIDDEN));
application/src/main/java/com/sconnect/server/config/SwaggerConfiguration.java:785:                SconnectErrorResponse.of("You don't have permission to perform this operation!", SconnectErrorCode.PERMISSION_DENIED, HttpStatus.FORBIDDEN)));
---
application/src/main/java/com/sconnect/server/config/SystemSetupFilter.java
application/src/main/java/com/sconnect/server/config/ScRuleEngineSecurityConfiguration.java
application/src/main/java/com/sconnect/server/config/SconnectSecurityConfiguration.java
```

## 工具调用 · `bash`

调用 ID：`call_00_tmhzO6AT74Yf1PP0YTen5200`

```text
{
  "description": "Read exception handler response shapes",
  "command": "cd app/deliverable/core/src; sed -n '100,175p' application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java; echo ...; sed -n '240,265p' application/src/main/java/com/sconnect/server/exception/SconnectErrorResponseHandler.java"
}
```

### 实际结果 · `bash` · `call_00_tmhzO6AT74Yf1PP0YTen5200`

```text
        return errorCodeToStatusMap.getOrDefault(errorCode, HttpStatus.INTERNAL_SERVER_ERROR);
    }

    @RequestMapping("/error")
    public ResponseEntity<Object> handleError(HttpServletRequest request) {
        HttpStatus httpStatus = Optional.ofNullable(request.getAttribute(RequestDispatcher.ERROR_STATUS_CODE))
                .map(status -> HttpStatus.resolve(Integer.parseInt(status.toString())))
                .orElse(HttpStatus.INTERNAL_SERVER_ERROR);
        String errorMessage = Optional.ofNullable(request.getAttribute(RequestDispatcher.ERROR_EXCEPTION))
                .map(e -> (ExceptionUtils.getMessage((Throwable) e)))
                .orElse(httpStatus.getReasonPhrase());
        return new ResponseEntity<>(SconnectErrorResponse.of(errorMessage, statusToErrorCode(httpStatus), httpStatus), httpStatus);
    }

    @Override
    @ExceptionHandler(AccessDeniedException.class)
    public void handle(HttpServletRequest request, HttpServletResponse response,
                       AccessDeniedException accessDeniedException) throws IOException,
            ServletException {
        if (!response.isCommitted()) {
            response.setContentType(MediaType.APPLICATION_JSON_VALUE);
            response.setStatus(HttpStatus.FORBIDDEN.value());
            JacksonUtil.writeValue(response.getWriter(),
                    SconnectErrorResponse.of("You don't have permission to perform this operation!",
                            SconnectErrorCode.PERMISSION_DENIED, HttpStatus.FORBIDDEN));
        }
    }

    @ExceptionHandler(Exception.class)
    public void handle(Exception exception, HttpServletResponse response) {
        log.debug("Processing exception {}", exception.getMessage(), exception);
        if (!response.isCommitted()) {
            try {
                response.setContentType(MediaType.APPLICATION_JSON_VALUE);

                if (exception instanceof SconnectException sconnectException) {
                    if (sconnectException.getErrorCode() == SconnectErrorCode.DATABASE) {
                        handleDatabaseException(sconnectException.getCause(), response);
                    } else if (sconnectException.getErrorCode() == SconnectErrorCode.ENTITIES_LIMIT_EXCEEDED) {
                        if (sconnectException.getCause() instanceof EntitiesLimitExceededException entitiesLimitExceededException) {
                            handleEntitiesLimitExceededException(entitiesLimitExceededException, response);
                        } else {
                            handleEntitiesLimitExceededException(sconnectException, response);
                        }
                    } else {
                        handleSconnectException(sconnectException, response);
                    }
                } else if (exception instanceof SystemSetupIncompleteException systemSetupIncompleteException) {
                    handleSystemSetupIncompleteException(systemSetupIncompleteException, response);
                } else if (exception instanceof SconnectRuntimeException sconnectRuntimeException) {
                    handleSconnectRuntimeException(sconnectRuntimeException, response);
                } else if (exception instanceof ScRateLimitsException rateLimitsException) {
                    handleRateLimitException(response, rateLimitsException);
                } else if (exception instanceof AccessDeniedException) {
                    handleAccessDeniedException(response);
                } else if (exception instanceof AuthenticationException authenticationException) {
                    handleAuthenticationException(authenticationException, response);
                } else if (exception instanceof MaxPayloadSizeExceededException maxPayloadSizeExceededException) {
                    handleMaxPayloadSizeExceededException(response, maxPayloadSizeExceededException);
                } else if (exception instanceof DataAccessException || exception instanceof PersistenceException) {
                    handleDatabaseException(exception, response);
                } else {
                    response.setStatus(HttpStatus.INTERNAL_SERVER_ERROR.value());
                    JacksonUtil.writeValue(response.getWriter(), SconnectErrorResponse.of(exception.getMessage(),
                            SconnectErrorCode.GENERAL, HttpStatus.INTERNAL_SERVER_ERROR));
                }
            } catch (IOException e) {
                log.error("Can't handle exception", e);
            }
        }
    }

    @Override
    protected ResponseEntity<Object> handleExceptionInternal(
            Exception ex, @Nullable Object body,
            HttpHeaders headers, HttpStatusCode statusCode,
...
        JacksonUtil.writeValue(response.getWriter(),
                JacksonUtil.fromBytes(((HttpClientErrorException) entitiesLimitExceededException.getCause()).getResponseBodyAsByteArray(), Object.class));
    }

    private void handleEntitiesLimitExceededException(EntitiesLimitExceededException entitiesLimitExceededException, HttpServletResponse response) throws IOException {
        EntityType entityType = entitiesLimitExceededException.getEntityType();
        Long limit = entitiesLimitExceededException.getLimit();
        response.setStatus(HttpStatus.FORBIDDEN.value());
        JacksonUtil.writeValue(response.getWriter(),
                SconnectEntitiesLimitExceededResponse.of(entitiesLimitExceededException.getMessage(), entityType, limit));
    }

    private void handleAccessDeniedException(HttpServletResponse response) throws IOException {
        response.setStatus(HttpStatus.FORBIDDEN.value());
        JacksonUtil.writeValue(response.getWriter(),
                SconnectErrorResponse.of("You don't have permission to perform this operation!",
                        SconnectErrorCode.PERMISSION_DENIED, HttpStatus.FORBIDDEN));

    }

    private void handleAuthenticationException(AuthenticationException authenticationException, HttpServletResponse response) throws IOException {
        response.setStatus(HttpStatus.UNAUTHORIZED.value());
        if (authenticationException instanceof BadCredentialsException || authenticationException instanceof UsernameNotFoundException) {
            JacksonUtil.writeValue(response.getWriter(), SconnectErrorResponse.of("Invalid username or password", SconnectErrorCode.AUTHENTICATION, HttpStatus.UNAUTHORIZED));
        } else if (authenticationException instanceof DisabledException) {
            JacksonUtil.writeValue(response.getWriter(), SconnectErrorResponse.of("User account is not active", SconnectErrorCode.AUTHENTICATION, HttpStatus.UNAUTHORIZED));
```

## 工具调用 · `bash`

调用 ID：`call_01_qsgvJzvpOjJyfq3Gjv2p6579`

```text
{
  "description": "Inspect security configuration",
  "command": "cd app/deliverable/core/src; grep -n \"api\\|permitAll\\|authenticated\\|MethodSecurity\\|EnableMethod\\|AccessDeniedHandler\\|authenticationEntryPoint\\|JwtAuthentication\" application/src/main/java/com/sconnect/server/config/SconnectSecurityConfiguration.java | head -60"
}
```

### 实际结果 · `bash` · `call_01_qsgvJzvpOjJyfq3Gjv2p6579`

```text
19:import org.springframework.security.config.annotation.method.configuration.EnableMethodSecurity;
44:import com.sconnect.server.service.security.auth.jwt.JwtAuthenticationProvider;
63:@EnableMethodSecurity
76:    public static final String API_ENTRY_POINT = "/api/**";
77:    public static final String TRENDZ_API_ENTRY_POINT = "/apiTrendz/**";
78:    public static final String TRENDZ_CONNECT_ENTRY_POINT = "/api/trendz/public/connect";
79:    public static final String TRENDZ_PUBLIC_API_ENTRY_POINT = "/apiTrendz/publicApi/**";
81:    public static final String DEVICE_API_ENTRY_POINT = "/api/v1/**";
82:    public static final String FORM_BASED_LOGIN_ENTRY_POINT = "/api/auth/login";
83:    public static final String PUBLIC_LOGIN_ENTRY_POINT = "/api/auth/login/public";
84:    public static final String TOKEN_REFRESH_ENTRY_POINT = "/api/auth/token";
85:    public static final String CURRENT_USER_ENTRY_POINT = "/api/auth/user";
86:    public static final String TWO_FACTOR_AUTH_ENTRY_POINT = "/api/auth/2fa/**";
87:    public static final String LOGOUT_ENTRY_POINT = "/api/auth/logout";
88:    public static final String SETUP_ENTRY_POINT = "/api/noauth/setup/**";
89:    public static final String DEVELOPMENT_MODE_PROBE_ENTRY_POINT = "/api/noauth/system/development";
92:     * {@code /api/noauth/**} prefix, which would also exempt the optional flows this filter keeps locked.
94:    public static final String LOGIN_WHITE_LABELING_ENTRY_POINT = "/api/noauth/whiteLabel/loginWhiteLabelParams";
99:    public static final String LOGIN_LOGO_ENTRY_POINT = "/api/noauth/whiteLabel/loginLogo/*/*";
100:    public static final String LOGIN_FAVICON_ENTRY_POINT = "/api/noauth/whiteLabel/loginFavicon/*/*";
101:    public static final String SELF_REGISTRATION_PARAMS_ENTRY_POINT = "/api/noauth/selfRegistration/signUpSelfRegistrationParams";
102:    public static final String OAUTH2_CLIENTS_ENTRY_POINT = "/api/noauth/oauth2Clients";
105:     * These live under {@code /api/2fa}, so {@link #TWO_FACTOR_AUTH_ENTRY_POINT} does not cover them; the
108:    public static final String TWO_FACTOR_AUTH_PROVIDERS_ENTRY_POINT = "/api/2fa/providers";
109:    public static final String TWO_FACTOR_AUTH_ACCOUNT_SETTINGS_ENTRY_POINT = "/api/2fa/account/settings";
110:    public static final String TWO_FACTOR_AUTH_ACCOUNT_CONFIG_GENERATE_ENTRY_POINT = "/api/2fa/account/config/generate";
111:    public static final String TWO_FACTOR_AUTH_ACCOUNT_CONFIG_SUBMIT_ENTRY_POINT = "/api/2fa/account/config/submit";
112:    public static final String TWO_FACTOR_AUTH_ACCOUNT_CONFIG_ENTRY_POINT = "/api/2fa/account/config";
117:    public static final String USER_PASSWORD_POLICY_ENTRY_POINT = "/api/noauth/userPasswordPolicy";
118:    public static final String RESET_PASSWORD_ENTRY_POINT = "/api/noauth/resetPassword";
120:     * GET /api/user/{userId} - the read the sign-in flow completes with. GET only, since {@code DELETE} shares
121:     * the path template, and a single identifier-shaped segment rather than {@code /api/user/*}, which would
124:    public static final String CURRENT_USER_BY_ID_ENTRY_POINT = "/api/user/{userId:[0-9a-fA-F-]{36}}";
125:    public static final String SYSTEM_PARAMS_ENTRY_POINT = "/api/system/params";
127:    public static final String WHITE_LABELING_PARAMS_ENTRY_POINT = "/api/whiteLabel/whiteLabelParams";
129:    public static final String CUSTOM_MENU_ENTRY_POINT = "/api/customMenu";
130:    public static final String ALLOWED_PERMISSIONS_ENTRY_POINT = "/api/permissions/allowedPermissions";
131:    protected static final String[] NON_TOKEN_BASED_AUTH_ENTRY_POINTS = new String[]{"/index.html", "/assets/**", "/static/**", "/api/noauth/**", "/webjars/**", "/api/images/public/**", "/api/v2/report/public/**", "/.well-known/**"};
155:            // Public by design, and left open unauthenticated at the Spring Security layer as well.
171:    public static final String WS_ENTRY_POINT = "/api/ws/**";
172:    public static final String MAIL_OAUTH2_PROCESSING_ENTRY_POINT = "/api/admin/mail/oauth2/code";
173:    public static final String DEVICE_CONNECTIVITY_CERTIFICATE_DOWNLOAD_ENTRY_POINT = "/api/device-connectivity/*/certificate/download";
183:    @Value("${server.http.max_payload_size:/api/image*/**=52428800;/api/resource/**=52428800;/api/**=16777216}")
187:    private SconnectErrorResponseHandler restAccessDeniedHandler;
211:    private JwtAuthenticationProvider jwtAuthenticationProvider;
215:    private ApiKeyAuthenticationProvider apiKeyAuthenticationProvider;
225:    @Qualifier("apiKeyHeaderTokenExtractor")
226:    private TokenExtractor apiKeyHeaderTokenExtractor;
286:                new ApiKeyTokenAuthenticationProcessingFilter(failureHandler, apiKeyHeaderTokenExtractor, matcher);
322:                apiKeyAuthenticationProvider,
341:                .authorizeHttpRequests((authorize) -> authorize.anyRequest().permitAll())
361:                        .requestMatchers(NON_TOKEN_BASED_AUTH_ENTRY_POINTS).permitAll() // static resources, user activation and password reset end-points (webjars included)
362:                        .requestMatchers(TRENDZ_NON_TOKEN_BASED_AUTH_ENTRY_POINTS).permitAll() // Trendz resources and end-points
369:                                WS_ENTRY_POINT).permitAll() // Protected WebSocket API End-points
370:                        .requestMatchers(TOKEN_BASED_AUTH_ENTRY_POINTS).authenticated() // Protected API End-points
371:                        .anyRequest().permitAll())
372:                .exceptionHandling(config -> config.accessDeniedHandler(restAccessDeniedHandler))
```

## 工具调用 · `bash`

调用 ID：`call_00_Pz3rp71GByqAd6bD7kTg2142`

```text
{
  "description": "Read Authority and security chain",
  "command": "cd app/deliverable/core/src; cat common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java; echo ---; sed -n '330,395p' application/src/main/java/com/sconnect/server/config/SconnectSecurityConfiguration.java"
}
```

### 实际结果 · `bash` · `call_00_Pz3rp71GByqAd6bD7kTg2142`

```text
// SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
// SPDX-License-Identifier: Apache-2.0
package com.sconnect.server.common.data.security;

public enum Authority {

    SYS_ADMIN(0),
    TENANT_ADMIN(1),
    CUSTOMER_USER(2),
    SIMULATION_ENGINEER(3),

    REFRESH_TOKEN(10),
    PRE_VERIFICATION_TOKEN(11),
    MFA_CONFIGURATION_TOKEN(12);

    private int code;

    Authority(int code) {
        this.code = code;
    }

    public int getCode() {
        return code;
    }

    public static Authority parse(String value) {
        Authority authority = null;
        if (value != null && value.length() != 0) {
            for (Authority current : Authority.values()) {
                if (current.name().equalsIgnoreCase(value)) {
                    authority = current;
                    break;
                }
            }
        }
        return authority;
    }
}
---
    @Bean
    @Order(0)
    SecurityFilterChain resources(HttpSecurity http) throws Exception {
        http
                .securityMatchers(matchers -> matchers
                        .requestMatchers("/*.js", "/*.css", "/*.ico", "/assets/**", "/static/**"))
                .headers(headers -> {
                    headers.defaultsDisabled();
                    headers.addHeaderWriter(new StaticHeadersWriter(HttpHeaders.CACHE_CONTROL, "max-age=0, public"));
                    httpSecurityHeadersCustomizer.customize(headers);
                })
                .authorizeHttpRequests((authorize) -> authorize.anyRequest().permitAll())
                .requestCache(RequestCacheConfigurer::disable)
                .securityContext(AbstractHttpConfigurer::disable)
                .sessionManagement(AbstractHttpConfigurer::disable);
        return http.build();
    }

    @Bean
    SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
        http.headers(headers -> {
                    headers.defaultsDisabled();
                    headers.cacheControl(config -> {});
                    headers.crossOriginOpenerPolicy(coop -> coop.policy(CrossOriginOpenerPolicy.SAME_ORIGIN));
                    httpSecurityHeadersCustomizer.customize(headers);
                })
                .cors(cors -> {})
                .csrf(AbstractHttpConfigurer::disable)
                .exceptionHandling(config -> {})
                .sessionManagement(config -> config.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
                .authorizeHttpRequests(config -> config
                        .requestMatchers(NON_TOKEN_BASED_AUTH_ENTRY_POINTS).permitAll() // static resources, user activation and password reset end-points (webjars included)
                        .requestMatchers(TRENDZ_NON_TOKEN_BASED_AUTH_ENTRY_POINTS).permitAll() // Trendz resources and end-points
                        .requestMatchers(
                                FORM_BASED_LOGIN_ENTRY_POINT, // Login end-point
                                PUBLIC_LOGIN_ENTRY_POINT, // Public login end-point
                                TOKEN_REFRESH_ENTRY_POINT, // Token refresh end-point
                                MAIL_OAUTH2_PROCESSING_ENTRY_POINT, // Mail oauth2 code processing url
                                DEVICE_CONNECTIVITY_CERTIFICATE_DOWNLOAD_ENTRY_POINT, // Device connectivity certificate (public)
                                WS_ENTRY_POINT).permitAll() // Protected WebSocket API End-points
                        .requestMatchers(TOKEN_BASED_AUTH_ENTRY_POINTS).authenticated() // Protected API End-points
                        .anyRequest().permitAll())
                .exceptionHandling(config -> config.accessDeniedHandler(restAccessDeniedHandler))
                .addFilterBefore(systemSetupFilter, LogoutFilter.class)
                .addFilterBefore(buildRestLoginProcessingFilter(), UsernamePasswordAuthenticationFilter.class)
                .addFilterBefore(buildRestPublicLoginProcessingFilter(), UsernamePasswordAuthenticationFilter.class)
                .addFilterBefore(buildJwtTokenAuthenticationProcessingFilter(), UsernamePasswordAuthenticationFilter.class)
                .addFilterBefore(buildApiKeyTokenAuthenticationProcessingFilter(), UsernamePasswordAuthenticationFilter.class)
                .addFilterBefore(buildRefreshTokenProcessingFilter(), UsernamePasswordAuthenticationFilter.class)
                .addFilterBefore(payloadSizeFilter(), UsernamePasswordAuthenticationFilter.class)
                .addFilterAfter(rateLimitProcessingFilter, UsernamePasswordAuthenticationFilter.class)
                .addFilterBefore(authExceptionHandler, buildRestLoginProcessingFilter().getClass());
        if (oauth2Configuration != null) {
            http.oauth2Login(login -> login
                    .authorizationEndpoint(config -> config
                            .authorizationRequestRepository(httpCookieOAuth2AuthorizationRequestRepository)
                            .authorizationRequestResolver(oAuth2AuthorizationRequestResolver))
                    .loginPage("/oauth2Login")
                    .loginProcessingUrl(oauth2Configuration.getLoginProcessingUrl())
                    .successHandler(oauth2AuthenticationSuccessHandler)
                    .failureHandler(oauth2AuthenticationFailureHandler));
        }
        return http.build();
    }

    @Bean
```

## 工具调用 · `bash`

调用 ID：`call_01_GTrFbxYTlydvG1evTP493777`

```text
{
  "description": "Check role switches in security code",
  "command": "cd app/deliverable/core/src; grep -rn \"getAuthority()\" --include=*.java application/src/main/java/com/sconnect/server/service/security application/src/main/java/com/sconnect/server/config application/src/main/java/com/sconnect/server/controller/AuthController.java | grep -v \"hasAnyAuthority\" | head -40"
}
```

### 实际结果 · `bash` · `call_01_GTrFbxYTlydvG1evTP493777`

```text
application/src/main/java/com/sconnect/server/service/security/auth/oauth2/Oauth2AuthenticationSuccessHandler.java:117:            return this.systemSecurityService.getBaseUrl(securityUser.getAuthority(), securityUser.getTenantId(), securityUser.getCustomerId(), request);
application/src/main/java/com/sconnect/server/service/security/auth/AbstractAuthenticationProvider.java:96:        if (user.getAuthority() == null) {
application/src/main/java/com/sconnect/server/service/security/auth/AbstractAuthenticationProvider.java:112:            Map<Resource, Set<Operation>> permissions = permissionsInfo.getPermissionsForAuthority(user.getAuthority());
application/src/main/java/com/sconnect/server/service/security/auth/rest/RestAuthenticationProvider.java:123:            if (user.getAuthority() == null) {
application/src/main/java/com/sconnect/server/service/security/model/token/JwtTokenFactory.java:75:        if (securityUser.getAuthority() == null) {
application/src/main/java/com/sconnect/server/service/security/model/SecurityUser.java:52:            authorities = Stream.of(SecurityUser.this.getAuthority())
application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java:47:        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), resource, true);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java:55:        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), resource, false);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java:66:        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), resource, true);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java:75:        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), resource, true);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java:84:        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), resource, false);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java:93:        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), Resource.groupResourceFromGroupType(entityGroup.getType()), true);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java:101:        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), Resource.groupResourceFromGroupType(entityGroup.getType()), true);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java:109:        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), Resource.CUSTOM_MENU, true);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java:117:        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), Resource.groupResourceFromGroupType(entityGroup.getType()), false);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java:126:        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), Resource.groupResourceFromGroupType(entityGroup.getType()), false);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultOwnersCacheService.java:246:        if (Authority.TENANT_ADMIN.equals(securityUser.getAuthority()) &&
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java:102:        if (Authority.SYS_ADMIN.equals(user.getAuthority())) {
application/src/main/java/com/sconnect/server/service/security/permission/SysAdminPermissions.java:102:            if (Authority.CUSTOMER_USER.equals(userEntity.getAuthority())) {
application/src/main/java/com/sconnect/server/controller/AuthController.java:164:            String baseUrl = systemSecurityService.getBaseUrl(user.getAuthority(), user.getTenantId(), user.getCustomerId(), request);
application/src/main/java/com/sconnect/server/controller/AuthController.java:215:        String baseUrl = systemSecurityService.getBaseUrl(user.getAuthority(), user.getTenantId(), user.getCustomerId(), request);
application/src/main/java/com/sconnect/server/controller/AuthController.java:264:            String baseUrl = systemSecurityService.getBaseUrl(user.getAuthority(), user.getTenantId(), user.getCustomerId(), request);
```

## 工具调用 · `bash`

调用 ID：`call_00_P0Ohp7amNzlJRG3gd5PM3787`

```text
{
  "description": "Read authentication provider permission handling",
  "command": "cd app/deliverable/core/src; sed -n '75,135p' application/src/main/java/com/sconnect/server/service/security/auth/AbstractAuthenticationProvider.java; echo ---; sed -n '100,160p' application/src/main/java/com/sconnect/server/service/security/auth/rest/RestAuthenticationProvider.java"
}
```

### 实际结果 · `bash` · `call_00_P0Ohp7amNzlJRG3gd5PM3787`

```text

        MergedUserPermissions userPermissions;
        try {
            userPermissions = userPermissionsService.getMergedPermissions(user, true);
        } catch (Exception e) {
            throw new BadCredentialsException("Failed to get user permissions", e);
        }

        return new SecurityUser(user, true, principal, userPermissions);
    }

    protected SecurityUser authenticateByUserId(TenantId tenantId, UserId userId, AuthorityPermissionsInfo permissionsInfo, boolean ignoreDisabled) {
        UserAuthDetails userAuthDetails = userAuthDetailsCache.getUserAuthDetails(tenantId, userId);
        if (userAuthDetails == null) {
            throw new UsernameNotFoundException("User with credentials not found");
        }
        if (!userAuthDetails.credentialsEnabled() && !ignoreDisabled) {
            throw new DisabledException("User is not active");
        }

        User user = userAuthDetails.user();
        if (user.getAuthority() == null) {
            throw new InsufficientAuthenticationException("User has no authority assigned");
        }

        UserPrincipal userPrincipal = new UserPrincipal(UserPrincipal.Type.USER_NAME, user.getEmail());

        MergedUserPermissions mergedPermissions;
        try {
            mergedPermissions = userPermissionsService.getMergedPermissions(user, false);
        } catch (Exception e) {
            log.warn("[{}] Failed to fetch merged user permissions", user.getId(), e);
            throw new BadCredentialsException("Failed to get user permissions", e);
        }

        MergedUserPermissions userPermissions;
        if (permissionsInfo != null) {
            Map<Resource, Set<Operation>> permissions = permissionsInfo.getPermissionsForAuthority(user.getAuthority());
            if (permissions != null && !permissions.isEmpty()) {
                Map<EntityGroupId, MergedGroupPermissionInfo> groupPermissions = ceilGroupPermissions(
                        mergedPermissions.getGroupPermissions(),
                        permissions
                );
                userPermissions = new MergedUserPermissions(permissions, groupPermissions);
                return new SecurityUser(user, true, userPrincipal, userPermissions);
            }
        }

        userPermissions = mergedPermissions;
        return new SecurityUser(user, true, userPrincipal, userPermissions);
    }


    /**
     * Filters the user's group permissions so that only operations allowed by the API key survive.
     * The API key's generic permission map (Resource → Set&lt;Operation&gt;) acts as a ceiling:
     * a group-specific WRITE on a DASHBOARD group, for example, is stripped out if the API key
     * does not grant WRITE (or ALL) on the DASHBOARD resource.
     * Groups whose entire operation set is removed by the filter are dropped from the result.
     * <p>
     * The ceiling check uses the entity-level resource (e.g. {@code EntityType.DEVICE → Resource.DEVICE}),
---

        return new UsernamePasswordAuthenticationToken(securityUser, null, securityUser.getAuthorities());
    }

    private SecurityUser authenticateByUsernameAndPassword(Authentication authentication, UserPrincipal userPrincipal, String username, String password) {
        User user = userService.findUserByEmail(TenantId.SYS_TENANT_ID, username);
        if (user == null) {
            throw new UsernameNotFoundException("User not found: " + username);
        }

        try {
            UserCredentials userCredentials = userService.findUserCredentialsByUserId(TenantId.SYS_TENANT_ID, user.getId());
            if (userCredentials == null) {
                throw new UsernameNotFoundException("User credentials not found");
            }

            try {
                systemSecurityService.validateUserCredentials(user.getTenantId(), userCredentials, username, password);
            } catch (LockedException e) {
                systemSecurityService.logLoginAction(user, authentication.getDetails(), ActionType.LOCKOUT, null);
                throw e;
            }

            if (user.getAuthority() == null) {
                throw new InsufficientAuthenticationException("User has no authority assigned");
            }

            MergedUserPermissions userPermissions;
            try {
                userPermissions = userPermissionsService.getMergedPermissions(user, false);
            } catch (Exception e) {
                throw new BadCredentialsException("Failed to get user permissions", e);
            }

            return new SecurityUser(user, userCredentials.isEnabled(), userPrincipal, userPermissions);
        } catch (Exception e) {
            systemSecurityService.logLoginAction(user, authentication.getDetails(), ActionType.LOGIN, e);
            throw e;
        }
    }

    private SecurityUser authenticateByPublicId(UserPrincipal userPrincipal, String publicId) {
        return super.authenticateByPublicId(publicId, "Public Id", userPrincipal);
    }

    @Override
    public boolean supports(Class<?> authentication) {
        return (UsernamePasswordAuthenticationToken.class.isAssignableFrom(authentication));
    }

}
```

## 工具调用 · `bash`

调用 ID：`call_01_g09iwmMICQUjYdXSfUfj1311`

```text
{
  "description": "Read authority permissions info",
  "command": "cd app/deliverable/core/src; cat common/data/src/main/java/com/sconnect/server/common/data/permission/AuthorityPermissionsInfo.java | sed -n '1,120p'"
}
```

### 实际结果 · `bash` · `call_01_g09iwmMICQUjYdXSfUfj1311`

```text
// SPDX-FileCopyrightText: Copyright ThingsBoard, Inc.
// SPDX-License-Identifier: BUSL-1.1
package com.sconnect.server.common.data.permission;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import com.sconnect.server.common.data.security.Authority;

import java.util.Map;
import java.util.Set;

@Data
@Schema
public class AuthorityPermissionsInfo {

    @Schema(description = "Map of permissions per authority level. Each authority (SYS_ADMIN, TENANT_ADMIN, CUSTOMER_USER) " +
            "can have different sets of resource permissions. " +
            "Format: {\"AUTHORITY\": {\"RESOURCE\": [\"OPERATION1\", \"OPERATION2\"]}}. " +
            "Example: {\"TENANT_ADMIN\": {\"DEVICE\": [\"READ\", \"WRITE\"], \"DASHBOARD\": [\"READ\"]}, " +
            "\"CUSTOMER_USER\": {\"DEVICE\": [\"READ\"]}}",
            example = "{\"TENANT_ADMIN\": {\"DEVICE\": [\"READ\", \"WRITE\"], \"ALARM\": [\"READ\", \"CREATE\"]}, " +
                    "\"CUSTOMER_USER\": {\"DEVICE\": [\"READ\"], \"ALARM\": [\"READ\"]}}")
    private Map<Authority, Map<Resource, Set<Operation>>> operationsByResource;

    public Map<Resource, Set<Operation>> getPermissionsForAuthority(Authority authority) {
        if (operationsByResource == null || authority == null) {
            return null;
        }
        return operationsByResource.get(authority);
    }

}
```

## 工具调用 · `bash`

调用 ID：`call_00_UkOv0cmGxBnzuiAehT8c8044`

```text
{
  "description": "Find user entity group assignment logic",
  "command": "cd app/deliverable/core/src; grep -rn \"Authority\\.\\|addEntityToEntityGroupAll\\|GROUP_TENANT_ADMINS\\|ROLE_TENANT_ADMIN\\|ROLE_CUSTOMER_USER\" --include=*.java dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java dao/src/main/java/com/sconnect/server/dao/service/UserCredentialsValidator.java 2>/dev/null | head -40"
}
```

### 实际结果 · `bash` · `call_00_UkOv0cmGxBnzuiAehT8c8044`

```text
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:345:                tenantId, EntityGroup.GROUP_TENANT_ADMINS_NAME, "Autogenerated Tenant Administrators group with all permissions.");
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:790:    public void addEntityToEntityGroupAll(TenantId tenantId, EntityId parentEntityId, EntityId entityId) {
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:791:        log.trace("Executing addEntityToEntityGroupAll, parentEntityId [{}], entityId [{}]", parentEntityId, entityId);
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:200:            user.setAuthority(Authority.CUSTOMER_USER);
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:202:            user.setAuthority(Authority.TENANT_ADMIN);
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:225:            oldUser = userValidator.validate(user, candidate -> candidate.getAuthority() == Authority.SIMULATION_ENGINEER
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:247:                    entityGroupService.addEntityToEntityGroupAll(user.getTenantId(), savedUser.getOwnerId(), savedUser.getId());
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:459:        return userDao.findAllByAuthority(Authority.SYS_ADMIN, pageLink);
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:470:        return userDao.findAllByAuthority(Authority.TENANT_ADMIN, pageLink);
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:475:        return userDao.findByAuthorityAndTenantsIds(Authority.TENANT_ADMIN, tenantsIds, pageLink);
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:480:        return userDao.findByAuthorityAndTenantProfilesIds(Authority.TENANT_ADMIN, tenantProfilesIds, pageLink);
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:783:                return user.getAuthority() == Authority.SYS_ADMIN;
```

## 工具调用 · `bash`

调用 ID：`call_01_hZJpHgkGlrnZo71OXvzF9475`

```text
{
  "description": "Search user group assignment references",
  "command": "cd app/deliverable/core/src; grep -rn \"addEntityToEntityGroupAll\\|addUserToEntityGroup\\|userGroup\\|TENANT_ADMIN\" --include=*.java dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java | head -30; echo ---; grep -rn \"Authority\" --include=*.java application/src/main/java/com/sconnect/server/service/entitiy/user/ScUserServiceImpl.java | head -30"
}
```

### 实际结果 · `bash` · `call_01_hZJpHgkGlrnZo71OXvzF9475`

```text
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:202:            user.setAuthority(Authority.TENANT_ADMIN);
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:247:                    entityGroupService.addEntityToEntityGroupAll(user.getTenantId(), savedUser.getOwnerId(), savedUser.getId());
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:470:        return userDao.findAllByAuthority(Authority.TENANT_ADMIN, pageLink);
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:475:        return userDao.findByAuthorityAndTenantsIds(Authority.TENANT_ADMIN, tenantsIds, pageLink);
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:480:        return userDao.findByAuthorityAndTenantProfilesIds(Authority.TENANT_ADMIN, tenantProfilesIds, pageLink);
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:729:            case TENANT_ADMINISTRATORS -> {
dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:765:            case TENANT_ADMINISTRATORS -> {
---
[stderr]
grep: application/src/main/java/com/sconnect/server/service/entitiy/user/ScUserServiceImpl.java: No such file or directory
```

## 工具调用 · `bash`

调用 ID：`call_00_FHLND0MPPQuyUVNa4pw22964`

```text
{
  "description": "Read default entity group setup",
  "command": "cd app/deliverable/core/src; sed -n '320,380p' dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java; echo ...; sed -n '775,825p' dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java"
}
```

### 实际结果 · `bash` · `call_00_FHLND0MPPQuyUVNa4pw22964`

```text

        // User Group 'Tenant Users' -> 'Tenant User' role -> Read only permissions

        EntityGroup tenantUsers = findOrCreateUserGroup(tenantId,
                tenantId, EntityGroup.GROUP_TENANT_USERS_NAME, "Autogenerated Tenant Users group with read-only permissions.");
        roleCreationLock.lock();
        try {
            log.trace("Executing findOrCreateTenantUserRole, TenantId [{}]", tenantId);
            Role tenantUserRole = roleService.findOrCreateTenantUserRole();
            log.trace("Executing findOrCreateUserGroupPermission, ParentEntityId [{}], groupType [{}], groupName [{}]", tenantId, tenantUsers.getType(), tenantUsers.getName());
            findOrCreateUserGroupPermission(tenantId, tenantUsers.getId(), tenantUserRole.getId());
        } catch (Exception e) {
            log.trace("Unexpected error during execution findOrCreateTenantUserRole & findOrCreateUserGroupPermission: ", e);
        } finally {
            roleCreationLock.unlock();
        }
        return tenantUsers;
    }

    @Override
    public EntityGroup findOrCreateTenantAdminsGroup(TenantId tenantId) {

        // User Group 'Tenant Administrators' -> 'Tenant Administrator' role -> All permissions

        EntityGroup tenantAdmins = findOrCreateUserGroup(tenantId,
                tenantId, EntityGroup.GROUP_TENANT_ADMINS_NAME, "Autogenerated Tenant Administrators group with all permissions.");
        roleCreationLock.lock();
        try {
            log.trace("Executing findOrCreateTenantAdminRole, TenantId [{}]", tenantId);
            Role tenantAdminRole = roleService.findOrCreateTenantAdminRole();
            log.trace("Executing findOrCreateUserGroupPermission, ParentEntityId [{}], groupType [{}], groupName [{}]", tenantId, tenantAdmins.getType(), tenantAdmins.getName());
            findOrCreateUserGroupPermission(tenantId, tenantAdmins.getId(), tenantAdminRole.getId());
        } catch (Exception e) {
            log.trace("Unexpected error during execution findOrCreateTenantAdminRole & findOrCreateUserGroupPermission: ", e);
        } finally {
            roleCreationLock.unlock();
        }
        return tenantAdmins;
    }

    @Override
    public EntityGroup findOrCreateCustomerUsersGroup(TenantId tenantId, CustomerId customerId, CustomerId parentCustomerId) {

        // User Group 'Customer Users' -> 'Customer User' role -> Read only permissions

        EntityGroup customerUsers = findOrCreateUserGroup(tenantId, customerId,
                EntityGroup.GROUP_CUSTOMER_USERS_NAME, "Autogenerated Customer Users group with read-only permissions.");
        roleCreationLock.lock();
        try {
            log.trace("Executing findOrCreateCustomerUserRole, TenantId [{}]", tenantId);
            Role customerUserRole = roleService.findOrCreateCustomerUserRole(tenantId, parentCustomerId);
            log.trace("Executing findOrCreateUserGroupPermission, ParentEntityId [{}], groupType [{}], groupName [{}]", tenantId, customerUsers.getType(), customerUsers.getName());
            findOrCreateUserGroupPermission(tenantId, customerUsers.getId(), customerUserRole.getId());
        } catch (Exception e) {
            log.trace("Unexpected error during execution findOrCreateCustomerUserRole & findOrCreateUserGroupPermission: ", e);
        } finally {
            roleCreationLock.unlock();
        }
        return customerUsers;
    }

...
            entityRelation.setTypeGroup(RelationTypeGroup.FROM_ENTITY_GROUP);
            entityRelation.setType(EntityRelation.CONTAINS_TYPE);
            return entityRelation;
        }).collect(Collectors.toList());
        relationService.saveRelations(tenantId, relations);
        for (EntityId entityId : entityIds) {
            eventPublisher.publishEvent(ActionEntityEvent.builder()
                    .tenantId(tenantId)
                    .entityId(entityId)
                    .actionType(ActionType.ADDED_TO_ENTITY_GROUP)
                    .entityGroup(entityGroup).build());
        }
    }

    @Override
    public void addEntityToEntityGroupAll(TenantId tenantId, EntityId parentEntityId, EntityId entityId) {
        log.trace("Executing addEntityToEntityGroupAll, parentEntityId [{}], entityId [{}]", parentEntityId, entityId);
        validateEntityId(parentEntityId, id -> INCORRECT_PARENT_ENTITY_ID + id);
        validateEntityId(entityId, id -> INCORRECT_ENTITY_ID + id);
        try {
            Optional<EntityGroup> entityGroup = findEntityGroupByTypeAndName(tenantId, parentEntityId, entityId.getEntityType(), EntityGroup.GROUP_ALL_NAME);
            if (entityGroup.isPresent()) {
                addEntityToEntityGroup(tenantId, entityGroup.get().getId(), entityId);
            } else {
                throw new DataValidationException("Group All of type " + entityId.getEntityType() + " is absent for entityId " + parentEntityId);
            }
        } catch (Exception e) {
            log.error("Unable to add entity to group All", e);
        }
    }

    @Override
    public void removeEntityFromEntityGroup(TenantId tenantId, EntityGroupId entityGroupId, EntityId entityId) {
        removeEntitiesFromEntityGroup(tenantId, entityGroupId, Collections.singletonList(entityId));
    }

    @Override
    public void removeEntitiesFromEntityGroup(TenantId tenantId, EntityGroupId entityGroupId, List<EntityId> entityIds) {
        log.trace("Executing removeEntitiesFromEntityGroup, entityGroupId [{}], entityIds [{}]", entityGroupId, entityIds);
        validateId(entityGroupId, id -> INCORRECT_ENTITY_GROUP_ID + id);
        EntityGroup entityGroup = entityGroupService.findEntityGroupById(tenantId, entityGroupId);
        if (isTenantAdminUserGroup(entityGroup)) {
            if (containsLastTenantAdmin(tenantId, entityIds.stream().map(UserId.class::cast).collect(Collectors.toList()))) {
                throw new IncorrectParameterException("At least one tenant administrator must remain!");
            }
        }
        entityIds.forEach(entityId -> removeEntityFromEntityGroup(tenantId, entityId, entityGroup));
    }

    private void removeEntityFromEntityGroup(TenantId tenantId, EntityId entityId, EntityGroup entityGroup) {
        log.trace("Executing removeEntityFromEntityGroup, entityGroupId [{}], entityId [{}]", entityGroup.getId(), entityId);
```

## 工具调用 · `bash`

调用 ID：`call_01_4pquo9v4z2RFrW78ROQi7468`

```text
{
  "description": "Find ScUserService implementation",
  "command": "cd app/deliverable/core/src; grep -rln \"class ScUserServiceImpl\\|interface ScUserService\" --include=*.java . | head; grep -rn \"Authority\\|saveUser\" --include=*.java application/src/main/java/com/sconnect/server/service/entitiy/user/ScUserServiceImpl.java 2>/dev/null | head -20"
}
```

### 实际结果 · `bash` · `call_01_4pquo9v4z2RFrW78ROQi7468`

```text
./application/src/main/java/com/sconnect/server/service/entitiy/user/ScUserService.java
```

## 工具调用 · `bash`

调用 ID：`call_00_N14D0yea9DmLXZmWbmpk9994`

```text
{
  "description": "Locate ScUserService implementation",
  "command": "cd app/deliverable/core/src; grep -rln \"implements ScUserService\\|ScUserService {\" --include=*.java . | head; echo ---; cat application/src/main/java/com/sconnect/server/service/entitiy/user/ScUserService.java | sed -n '1,120p'"
}
```

### 实际结果 · `bash` · `call_00_N14D0yea9DmLXZmWbmpk9994`

```text
./application/src/main/java/com/sconnect/server/service/entitiy/user/DefaultUserService.java
./application/src/main/java/com/sconnect/server/service/entitiy/user/ScUserService.java
---
// SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
// SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
// SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
package com.sconnect.server.service.entitiy.user;

import jakarta.servlet.http.HttpServletRequest;
import com.sconnect.server.common.data.User;
import com.sconnect.server.common.data.UserActivationLink;
import com.sconnect.server.common.data.exception.SconnectException;
import com.sconnect.server.common.data.group.EntityGroup;
import com.sconnect.server.common.data.id.CustomerId;
import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.common.data.id.UserId;
import com.sconnect.server.common.data.security.Authority;

import java.util.List;

public interface ScUserService {

    User save(TenantId tenantId, CustomerId customerId, Authority authority, User scUser,
              boolean sendActivationMail, HttpServletRequest request,
              EntityGroup entityGroup, User user) throws SconnectException;

    User save(TenantId tenantId, CustomerId customerId, Authority authority, User scUser,
              boolean sendActivationMail, HttpServletRequest request,
              List<EntityGroup> entityGroups, User user) throws SconnectException;

    void delete(TenantId tenantId, CustomerId customerId, User user, User responsibleUser) throws SconnectException;

    UserActivationLink getActivationLink(TenantId tenantId, CustomerId customerId, Authority authority, UserId userId, HttpServletRequest request) throws SconnectException;

}
```

## 工具调用 · `bash`

调用 ID：`call_01_wiVsEW7fcyIc2PSzTCcf9463`

```text
{
  "description": "Read merged permissions composition",
  "command": "cd app/deliverable/core/src; grep -rn \"toMergedUserPermissions\" -A 50 application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java | sed -n '1,80p'"
}
```

### 实际结果 · `bash` · `call_01_wiVsEW7fcyIc2PSzTCcf9463`

```text
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java:116:                result = Futures.transform(permissions, groupPermissions -> toMergedUserPermissions(user.getTenantId(), groupPermissions), dbCallbackExecutorService).get();
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-117-            } catch (InterruptedException | ExecutionException e) {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-118-                throw new SconnectException(e, SconnectErrorCode.GENERAL);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-119-            }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-120-            putMergedPermissionsToCache(user.getTenantId(), user.getCustomerId(), user.getId(), result);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-121-        }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-122-        return result;
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-123-    }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-124-
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-125-    @Override
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-126-    public void onRoleUpdated(Role role) throws SconnectException {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-127-        PageData<GroupPermission> groupPermissions =
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-128-                groupPermissionService.findGroupPermissionByTenantIdAndRoleId(role.getTenantId(), role.getId(), new PageLink(Integer.MAX_VALUE));
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-129-        Set<EntityGroupId> uniqueUserGroups = new HashSet<>();
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-130-        for (GroupPermission gpe : groupPermissions.getData()) {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-131-            uniqueUserGroups.add(gpe.getUserGroupId());
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-132-        }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-133-        evictCacheForUserGroups(role.getTenantId(), uniqueUserGroups, false);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-134-    }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-135-
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-136-    @Override
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-137-    public void onGroupPermissionUpdated(GroupPermission groupPermission) throws SconnectException {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-138-        evictCacheForUserGroups(groupPermission.getTenantId(), Collections.singleton(groupPermission.getUserGroupId()), groupPermission.isPublic());
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-139-    }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-140-
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-141-    @Override
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-142-    public void onGroupPermissionDeleted(GroupPermission groupPermission) throws SconnectException {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-143-        evictCacheForUserGroups(groupPermission.getTenantId(), Collections.singleton(groupPermission.getUserGroupId()), groupPermission.isPublic());
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-144-    }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-145-
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-146-    @Override
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-147-    public void onUserUpdatedOrRemoved(User user) {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-148-        evictMergedPermissionsToCache(user.getTenantId(), user.getCustomerId(), user.getId());
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-149-    }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-150-
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-151-    private void evictCacheForUserGroups(TenantId tenantId, Set<EntityGroupId> uniqueUserGroups, boolean isPublic) throws SconnectException {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-152-        Map<EntityId, Set<EntityId>> usersByOwnerMap = new HashMap<>();
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-153-        for (EntityGroupId userGroupId : uniqueUserGroups) {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-154-            EntityGroup userGroup = entityGroupService.findEntityGroupById(tenantId, userGroupId);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-155-            try {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-156-                List<EntityId> entityIds;
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-157-                if (isPublic) {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-158-                    entityIds = Collections.singletonList(new UserId(EntityId.NULL_UUID));
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-159-                } else {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-160-                    entityIds = entityGroupService.findAllEntityIdsAsync(tenantId, userGroupId, new PageLink(Integer.MAX_VALUE)).get();
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-161-                }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-162-                usersByOwnerMap.computeIfAbsent(userGroup.getOwnerId(), ownerId -> new HashSet<>()).addAll(entityIds);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-163-            } catch (InterruptedException | ExecutionException e) {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-164-                throw new SconnectException(e, SconnectErrorCode.GENERAL);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-165-            }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-166-        }
--
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java:201:    private MergedUserPermissions toMergedUserPermissions(TenantId tenantId, List<GroupPermission> groupPermissions) {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-202-        Map<Resource, Set<Operation>> genericPermissions = new HashMap<>();
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-203-        Map<EntityGroupId, MergedGroupPermissionInfo> groupSpecificPermissions = new HashMap<>();
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-204-        for (GroupPermission groupPermission : groupPermissions) {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-205-            Role role = roleService.findRoleById(tenantId, groupPermission.getRoleId());
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-206-            if (role.getType() == RoleType.GENERIC) {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-207-                addGenericRolePermissions(role, genericPermissions);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-208-            } else {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-209-                addGroupSpecificRolePermissions(role, groupSpecificPermissions, groupPermission);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-210-            }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-211-        }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-212-        return new MergedUserPermissions(genericPermissions, groupSpecificPermissions);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-213-    }
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-214-
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-215-    private void addGenericRolePermissions(Role role, Map<Resource, Set<Operation>> target) {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-216-        Map<Resource, Set<Operation>> rolePermissions = parsePermissions(role.getPermissions());
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-217-
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-218-        JsonNode excludedNode = role.getExcludedPermissions();
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-219-        if (excludedNode != null && !excludedNode.isEmpty()) {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-220-            Map<Resource, Set<Operation>> excludedPermissions = parsePermissions(excludedNode);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-221-
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-222-            rolePermissions = expandResourceAll(rolePermissions);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-223-            expandOperationAll(rolePermissions);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-224-
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-225-            excludedPermissions = expandResourceAll(excludedPermissions);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-226-            expandOperationAll(excludedPermissions);
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-227-
application/src/main/java/com/sconnect/server/service/security/permission/DefaultUserPermissionsService.java-228-            for (Map.Entry<Resource, Set<Operation>> excluded : excludedPermissions.entrySet()) {
```

## 工具调用 · `bash`

调用 ID：`call_00_7a2RXPn0XOk94nBZgSMf3973`

```text
{
  "description": "Read DefaultUserService save flow",
  "command": "cd app/deliverable/core/src; grep -n \"Authority\\|saveUser\\|sendActivation\\|TENANT_ADMIN\\|CUSTOMER_USER\\|SYS_ADMIN\\|public User save\\|entityGroup\\|activation\" application/src/main/java/com/sconnect/server/service/entitiy/user/DefaultUserService.java | head -60"
}
```

### 实际结果 · `bash` · `call_00_7a2RXPn0XOk94nBZgSMf3973`

```text
22:import com.sconnect.server.common.data.security.Authority;
44:    public User save(TenantId tenantId, CustomerId customerId, Authority authority, User scUser, boolean sendActivationMail,
45:                     HttpServletRequest request, EntityGroup entityGroup, User user) throws SconnectException {
47:                sendActivationMail, request, entityGroup != null ? Collections.singletonList(entityGroup) : null, user);
51:    public User save(TenantId tenantId, CustomerId customerId, Authority authority, User scUser, boolean sendActivationMail,
52:                     HttpServletRequest request, List<EntityGroup> entityGroups, User user) throws SconnectException {
55:            boolean sendEmail = scUser.getId() == null && sendActivationMail;
56:            User savedUser = checkNotNull(userService.saveUser(tenantId, scUser));
61:                if (scUser.getId() == null && authority == Authority.SYS_ADMIN) {
62:                    EntityGroup admins = entityGroupService.findOrCreateTenantAdminsGroup(savedUser.getTenantId());
63:                    entityGroupService.addEntityToEntityGroup(savedUser.getTenantId(), admins.getId(), savedUser.getId());
66:                } else if (!CollectionUtils.isEmpty(entityGroups) && scUser.getId() == null) {
67:                    for (EntityGroup entityGroup : entityGroups) {
68:                        entityGroupService.addEntityToEntityGroup(savedUser.getTenantId(), entityGroup.getId(), savedUser.getId());
70:                                ActionType.ADDED_TO_ENTITY_GROUP, user, savedUser.getId().toString(), entityGroup.getId().toString(), entityGroup.getName());
76:                UserActivationLink activationLink = getActivationLink(tenantId, customerId, authority, savedUser.getId(), request);
78:                    mailService.sendActivationEmail(tenantId, activationLink.value(), activationLink.ttlMs(), savedUser.getEmail());
81:                    throw new SconnectException("Couldn't send user activation email", SconnectErrorCode.GENERAL);
108:    public UserActivationLink getActivationLink(TenantId tenantId, CustomerId customerId, Authority authority, UserId userId, HttpServletRequest request) throws SconnectException {
```

## 工具调用 · `bash`

调用 ID：`call_00_h5fezKmaEhYTcpnBQ7VK3109`

```text
{
  "description": "Read DefaultUserService",
  "command": "cd app/deliverable/core/src; sed -n '1,160p' application/src/main/java/com/sconnect/server/service/entitiy/user/DefaultUserService.java"
}
```

### 实际结果 · `bash` · `call_00_h5fezKmaEhYTcpnBQ7VK3109`

```text
// SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
// SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
// SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
package com.sconnect.server.service.entitiy.user;

import jakarta.servlet.http.HttpServletRequest;
import lombok.AllArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.util.CollectionUtils;
import com.sconnect.rule.engine.api.MailService;
import com.sconnect.server.common.data.EntityType;
import com.sconnect.server.common.data.User;
import com.sconnect.server.common.data.UserActivationLink;
import com.sconnect.server.common.data.audit.ActionType;
import com.sconnect.server.common.data.exception.SconnectErrorCode;
import com.sconnect.server.common.data.exception.SconnectException;
import com.sconnect.server.common.data.group.EntityGroup;
import com.sconnect.server.common.data.id.CustomerId;
import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.common.data.id.UserId;
import com.sconnect.server.common.data.security.Authority;
import com.sconnect.server.common.data.security.UserCredentials;
import com.sconnect.server.dao.user.UserService;
import com.sconnect.server.queue.util.ScCoreComponent;
import com.sconnect.server.service.entitiy.AbstractScEntityService;
import com.sconnect.server.service.security.system.SystemSecurityService;

import java.util.Collections;
import java.util.List;
import java.util.concurrent.TimeUnit;

@Service
@ScCoreComponent
@AllArgsConstructor
@Slf4j
public class DefaultUserService extends AbstractScEntityService implements ScUserService {

    private final UserService userService;
    private final MailService mailService;
    private final SystemSecurityService systemSecurityService;

    @Override
    public User save(TenantId tenantId, CustomerId customerId, Authority authority, User scUser, boolean sendActivationMail,
                     HttpServletRequest request, EntityGroup entityGroup, User user) throws SconnectException {
        return save(tenantId, customerId, authority, scUser,
                sendActivationMail, request, entityGroup != null ? Collections.singletonList(entityGroup) : null, user);
    }

    @Override
    public User save(TenantId tenantId, CustomerId customerId, Authority authority, User scUser, boolean sendActivationMail,
                     HttpServletRequest request, List<EntityGroup> entityGroups, User user) throws SconnectException {
        ActionType actionType = scUser.getId() == null ? ActionType.ADDED : ActionType.UPDATED;
        try {
            boolean sendEmail = scUser.getId() == null && sendActivationMail;
            User savedUser = checkNotNull(userService.saveUser(tenantId, scUser));

            // Sys Admins do not have entity groups
            if (!scUser.isSystemAdmin()) {
                // Add Tenant Admins to 'Tenant Administrators' user group if created by Sys Admin
                if (scUser.getId() == null && authority == Authority.SYS_ADMIN) {
                    EntityGroup admins = entityGroupService.findOrCreateTenantAdminsGroup(savedUser.getTenantId());
                    entityGroupService.addEntityToEntityGroup(savedUser.getTenantId(), admins.getId(), savedUser.getId());
                    logEntityActionService.logEntityAction(tenantId, savedUser.getId(), savedUser, customerId,
                            ActionType.ADDED_TO_ENTITY_GROUP, user);
                } else if (!CollectionUtils.isEmpty(entityGroups) && scUser.getId() == null) {
                    for (EntityGroup entityGroup : entityGroups) {
                        entityGroupService.addEntityToEntityGroup(savedUser.getTenantId(), entityGroup.getId(), savedUser.getId());
                        logEntityActionService.logEntityAction(tenantId, savedUser.getId(), savedUser, customerId,
                                ActionType.ADDED_TO_ENTITY_GROUP, user, savedUser.getId().toString(), entityGroup.getId().toString(), entityGroup.getName());
                    }
                }
            }

            if (sendEmail) {
                UserActivationLink activationLink = getActivationLink(tenantId, customerId, authority, savedUser.getId(), request);
                try {
                    mailService.sendActivationEmail(tenantId, activationLink.value(), activationLink.ttlMs(), savedUser.getEmail());
                } catch (SconnectException e) {
                    userService.deleteUser(tenantId, savedUser);
                    throw new SconnectException("Couldn't send user activation email", SconnectErrorCode.GENERAL);
                }
            }
            logEntityActionService.logEntityAction(tenantId, savedUser.getId(), savedUser, customerId, actionType, user);
            return savedUser;
        } catch (Exception e) {
            logEntityActionService.logEntityAction(tenantId, emptyId(EntityType.USER), scUser, actionType, user, e);
            throw e;
        }
    }

    @Override
    public void delete(TenantId tenantId, CustomerId customerId, User user, User responsibleUser) throws SconnectException {
        ActionType actionType = ActionType.DELETED;
        UserId userId = user.getId();

        try {
            userService.deleteUser(tenantId, user);
            logEntityActionService.logEntityAction(tenantId, userId, user, customerId, actionType, responsibleUser, customerId.toString());
        } catch (Exception e) {
            logEntityActionService.logEntityAction(tenantId, emptyId(EntityType.USER),
                    actionType, responsibleUser, e, userId.toString());
            throw e;
        }
    }

    @Override
    public UserActivationLink getActivationLink(TenantId tenantId, CustomerId customerId, Authority authority, UserId userId, HttpServletRequest request) throws SconnectException {
        UserCredentials userCredentials = userService.findUserCredentialsByUserId(tenantId, userId);
        if (!userCredentials.isEnabled() && userCredentials.getActivateToken() != null) {
            userCredentials = userService.checkUserActivationToken(tenantId, userCredentials);
            String baseUrl = systemSecurityService.getBaseUrl(authority, tenantId, customerId, request);
            String link = baseUrl + "/api/noauth/activate?activateToken=" + userCredentials.getActivateToken();
            return new UserActivationLink(link, userCredentials.getActivationTokenTtl());
        } else {
            throw new SconnectException("User is already activated!", SconnectErrorCode.BAD_REQUEST_PARAMS);
        }
    }

}
```

## 工具调用 · `bash`

调用 ID：`call_00_dvkAZ18gef5UM8UD4IYg1776`

```text
{
  "description": "Find default All group permissions",
  "command": "cd app/deliverable/core/src; grep -n \"GROUP_ALL_NAME\\|findOrCreateUserGroupPermission\\|roleService\\.\\|findOrCreate.*Role\" dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java | head -40; echo ---; grep -rn \"GROUP_ALL_NAME\" --include=*.java dao/src/main/java | head -20"
}
```

### 实际结果 · `bash` · `call_00_dvkAZ18gef5UM8UD4IYg1776`

```text
240:        entityGroup.setName(EntityGroup.GROUP_ALL_NAME);
327:            log.trace("Executing findOrCreateTenantUserRole, TenantId [{}]", tenantId);
328:            Role tenantUserRole = roleService.findOrCreateTenantUserRole();
329:            log.trace("Executing findOrCreateUserGroupPermission, ParentEntityId [{}], groupType [{}], groupName [{}]", tenantId, tenantUsers.getType(), tenantUsers.getName());
330:            findOrCreateUserGroupPermission(tenantId, tenantUsers.getId(), tenantUserRole.getId());
332:            log.trace("Unexpected error during execution findOrCreateTenantUserRole & findOrCreateUserGroupPermission: ", e);
348:            log.trace("Executing findOrCreateTenantAdminRole, TenantId [{}]", tenantId);
349:            Role tenantAdminRole = roleService.findOrCreateTenantAdminRole();
350:            log.trace("Executing findOrCreateUserGroupPermission, ParentEntityId [{}], groupType [{}], groupName [{}]", tenantId, tenantAdmins.getType(), tenantAdmins.getName());
351:            findOrCreateUserGroupPermission(tenantId, tenantAdmins.getId(), tenantAdminRole.getId());
353:            log.trace("Unexpected error during execution findOrCreateTenantAdminRole & findOrCreateUserGroupPermission: ", e);
369:            log.trace("Executing findOrCreateCustomerUserRole, TenantId [{}]", tenantId);
370:            Role customerUserRole = roleService.findOrCreateCustomerUserRole(tenantId, parentCustomerId);
371:            log.trace("Executing findOrCreateUserGroupPermission, ParentEntityId [{}], groupType [{}], groupName [{}]", tenantId, customerUsers.getType(), customerUsers.getName());
372:            findOrCreateUserGroupPermission(tenantId, customerUsers.getId(), customerUserRole.getId());
374:            log.trace("Unexpected error during execution findOrCreateCustomerUserRole & findOrCreateUserGroupPermission: ", e);
390:            log.trace("Executing findOrCreateCustomerAdminRole, TenantId [{}]", tenantId);
391:            Role customerAdminRole = roleService.findOrCreateCustomerAdminRole(tenantId, parentCustomerId);
392:            log.trace("Executing findOrCreateUserGroupPermission, ParentEntityId [{}], groupType [{}], groupName [{}]", tenantId, customerAdmins.getType(), customerAdmins.getName());
393:            findOrCreateUserGroupPermission(tenantId, customerAdmins.getId(), customerAdminRole.getId());
395:            log.trace("Unexpected error during execution findOrCreateCustomerAdminRole & findOrCreateUserGroupPermission: ", e);
408:            log.trace("Executing findOrCreatePublicUserRole, TenantId [{}]", tenantId);
409:            Role publicUserRole = roleService.findOrCreatePublicUserRole(tenantId, customerId);
410:            log.trace("Executing findOrCreateUserGroupPermission, ParentEntityId [{}], groupType [{}], groupName [{}]", tenantId, publicUsers.getType(), publicUsers.getName());
411:            findOrCreateUserGroupPermission(tenantId, publicUsers.getId(), publicUserRole.getId());
413:            log.trace("Unexpected error during execution findOrCreatePublicUserRole & findOrCreateUserGroupPermission: ", e);
469:            Role publicUserEntityGroupRole = roleService.findOrCreatePublicUsersEntityGroupRole(tenantId, customer.getId());
470:            findOrCreateEntityGroupPermission(tenantId, group.getId(), group.getType(), publicUsers.getId(), publicUserEntityGroupRole.getId(), true);
473:            Role readOnlyGroupRole = roleService.findOrCreateReadOnlyEntityGroupRole(tenantId, null);
475:            findOrCreateEntityGroupPermission(tenantId, group.getId(), group.getType(), customerUsers.getId(), readOnlyGroupRole.getId(), false);
488:    private GroupPermission findOrCreateUserGroupPermission(TenantId tenantId, EntityGroupId userGroupId, RoleId roleId) {
795:            Optional<EntityGroup> entityGroup = findEntityGroupByTypeAndName(tenantId, parentEntityId, entityId.getEntityType(), EntityGroup.GROUP_ALL_NAME);
1291:                    tenantAdminRoleId = roleService.findOrCreateTenantAdminRole().getId();
---
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:240:        entityGroup.setName(EntityGroup.GROUP_ALL_NAME);
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:795:            Optional<EntityGroup> entityGroup = findEntityGroupByTypeAndName(tenantId, parentEntityId, entityId.getEntityType(), EntityGroup.GROUP_ALL_NAME);
dao/src/main/java/com/sconnect/server/dao/customer/CustomerServiceImpl.java:346:        Optional<EntityGroup> entityGroup = entityGroupService.findEntityGroupByTypeAndName(tenantId, customerId, EntityType.CUSTOMER, EntityGroup.GROUP_ALL_NAME);
```

## 工具调用 · `bash`

调用 ID：`call_01_ET2VBDzZ4BMXruD30fy36865`

```text
{
  "description": "Read General role creation",
  "command": "cd app/deliverable/core/src; grep -rn \"roleService.findOrCreate\\|findOrCreateRole\" --include=*.java dao/src/main/java/com/sconnect/server/dao/group/*.java | head -20; echo ---; sed -n '220,260p' dao/src/main/java/com/sconnect/server/dao/role/RoleServiceImpl.java"
}
```

### 实际结果 · `bash` · `call_01_ET2VBDzZ4BMXruD30fy36865`

```text
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:328:            Role tenantUserRole = roleService.findOrCreateTenantUserRole();
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:349:            Role tenantAdminRole = roleService.findOrCreateTenantAdminRole();
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:370:            Role customerUserRole = roleService.findOrCreateCustomerUserRole(tenantId, parentCustomerId);
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:391:            Role customerAdminRole = roleService.findOrCreateCustomerAdminRole(tenantId, parentCustomerId);
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:409:            Role publicUserRole = roleService.findOrCreatePublicUserRole(tenantId, customerId);
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:469:            Role publicUserEntityGroupRole = roleService.findOrCreatePublicUsersEntityGroupRole(tenantId, customer.getId());
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:473:            Role readOnlyGroupRole = roleService.findOrCreateReadOnlyEntityGroupRole(tenantId, null);
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:1291:                    tenantAdminRoleId = roleService.findOrCreateTenantAdminRole().getId();
---
    @Override
    public Role findOrCreateTenantUserRole() {
        return findOrCreateRole(TenantId.SYS_TENANT_ID, null, RoleType.GENERIC, Role.ROLE_TENANT_USER_NAME,
                GroupPermission.TENANT_READ_ONLY_USER_PERMISSIONS, "Autogenerated Tenant User role with read-only permissions.");
    }

    @Override
    public Role findOrCreateTenantAdminRole() {
        return findOrCreateRole(TenantId.SYS_TENANT_ID, null, RoleType.GENERIC, Role.ROLE_TENANT_ADMIN_NAME,
                GroupPermission.ALL_PERMISSIONS, "Autogenerated Tenant Administrator role with all permissions.");
    }

    @Override
    public Role findOrCreateCustomerUserRole(TenantId tenantId, CustomerId customerId) {
        return findOrCreateRole(tenantId, customerId, RoleType.GENERIC, Role.ROLE_CUSTOMER_USER_NAME,
                GroupPermission.READ_ONLY_USER_PERMISSIONS,
                "Autogenerated Customer User role with read-only permissions.");
    }

    @Override
    public Role findOrCreateCustomerAdminRole(TenantId tenantId, CustomerId customerId) {
        return findOrCreateRole(tenantId, customerId, RoleType.GENERIC, Role.ROLE_CUSTOMER_ADMIN_NAME,
                GroupPermission.ALL_PERMISSIONS,
                "Autogenerated Customer Administrator role with all permissions.");
    }

    @Override
    public Role findOrCreatePublicUsersEntityGroupRole(TenantId tenantId, CustomerId customerId) {
        return findOrCreateRole(tenantId, customerId, RoleType.GROUP, Role.ROLE_PUBLIC_USER_ENTITY_GROUP_NAME,
                GroupPermission.PUBLIC_USER_ENTITY_GROUP_PERMISSIONS, "Autogenerated Public User group role with read-only permissions.");
    }

    @Override
    public Role findOrCreatePublicUserRole(TenantId tenantId, CustomerId customerId) {
        return findOrCreateRole(tenantId, customerId, RoleType.GENERIC, Role.ROLE_PUBLIC_USER_NAME,
                GroupPermission.PUBLIC_USER_PERMISSIONS, "Autogenerated Public User role with read-only permissions.");
    }

    @Override
    public Role findOrCreateReadOnlyEntityGroupRole(TenantId tenantId, CustomerId customerId) {
        return findOrCreateRole(tenantId, customerId, RoleType.GROUP, Role.ROLE_READ_ONLY_ENTITY_GROUP_NAME,
```

## 工具调用 · `bash`

调用 ID：`call_00_Aj9YkyBMNKsngEb6BtgK1200`

```text
{
  "description": "Check BaseController tenant context",
  "command": "cd app/deliverable/core/src; grep -n \"protected TenantId getTenantId\\|TenantId getTenantId()\" -A 12 application/src/main/java/com/sconnect/server/controller/BaseController.java | head -30; echo ---; grep -n \"getTenantId()\" application/src/main/java/com/sconnect/server/controller/UserController.java | head"
}
```

### 实际结果 · `bash` · `call_00_Aj9YkyBMNKsngEb6BtgK1200`

```text
825:    protected TenantId getTenantId() throws SconnectException {
826-        return getCurrentUser().getTenantId();
827-    }
828-
829-    Customer checkCustomerId(CustomerId customerId, Operation operation) throws SconnectException {
830-        return checkEntityId(customerId, customerService::findCustomerById, operation);
831-    }
832-
833-    CustomerInfo checkCustomerInfoId(CustomerId customerId, Operation operation) throws SconnectException {
834-        return checkEntityId(customerId, customerService::findCustomerInfoById, operation);
835-    }
836-
837-    CustomMenu checkCustomMenuId(CustomMenuId customMenuId, Operation operation) throws SconnectException {
---
197:        UserCredentials credentials = userService.findUserCredentialsByUserId(authUser.getTenantId(), userId);
224:                 (user.getTenantId() != null && !user.getTenantId().equals(getCurrentUser().getTenantId())))) {
229:            user.setTenantId(getCurrentUser().getTenantId());
268:                User prevUser = userService.findUserById(getTenantId(), user.getId());
286:        return scUserService.save(getTenantId(), getCurrentUser().getCustomerId(), getCurrentUser().getAuthority(),
300:        User user = checkNotNull(userService.findUserByEmail(securityUser.getTenantId(), email));
303:        UserActivationLink activationLink = scUserService.getActivationLink(securityUser.getTenantId(), securityUser.getCustomerId(), securityUser.getAuthority(), user.getId(), request);
305:            mailService.sendActivationEmail(securityUser.getTenantId(), activationLink.value(), activationLink.ttlMs(), email);
334:        return scUserService.getActivationLink(securityUser.getTenantId(), securityUser.getCustomerId(), securityUser.getAuthority(), userId, request);
352:        if (user.getAuthority() == Authority.TENANT_ADMIN && entityGroupService.containsLastTenantAdmin(user.getTenantId(), List.of(user.getId()))) {
```

## 工具调用 · `bash`

调用 ID：`call_01_A9Mh7KwFab60mZBKF6Ff0228`

```text
{
  "description": "Check UserController tenant-scoped logic",
  "command": "cd app/deliverable/core/src; grep -n \"checkUserInfo\\|checkUserId\\|Operation.READ\\|checkEntityWithGroupIds\" application/src/main/java/com/sconnect/server/controller/UserController.java | head -20; echo ---; sed -n '1,60p' application/src/main/java/com/sconnect/server/controller/UserController.java"
}
```

### 实际结果 · `bash` · `call_01_A9Mh7KwFab60mZBKF6Ff0228`

```text
147:        User user = checkUserId(userId, Operation.READ);
148:        checkUserInfo(user);
164:        UserInfo user = checkUserInfoId(userId, Operation.READ);
165:        checkUserInfo(user);
195:        User user = checkUserId(userId, Operation.IMPERSONATE);
243:                EntityGroup entityGroup = checkEntityGroupId(entityGroupId, Operation.READ);
261:            checkEntityWithGroupIds(user.getId(), user, Resource.USER, entityGroupIds);
301:        accessControlService.checkPermission(securityUser, Resource.USER, Operation.READ, user.getId(), user);
332:        checkUserId(userId, Operation.READ);
348:        User user = checkUserId(userId, Operation.DELETE);
378:        accessControlService.checkPermission(getCurrentUser(), Resource.USER, Operation.READ);
404:        checkCustomerId(customerId, Operation.READ);
405:        accessControlService.checkPermission(getCurrentUser(), Resource.USER, Operation.READ);
464:        accessControlService.checkPermission(getCurrentUser(), Resource.USER, Operation.READ);
490:                Operation.READ, null, pageLink);
511:        accessControlService.checkPermission(getCurrentUser(), Resource.USER, Operation.READ);
551:        accessControlService.checkPermission(getCurrentUser(), Resource.USER, Operation.READ);
554:        checkCustomerId(customerId, Operation.READ);
603:        checkUserId(userId, Operation.WRITE);
680:        EntityGroup entityGroup = checkEntityGroupId(entityGroupId, Operation.READ);
---
// SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
// SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
// SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
package com.sconnect.server.controller;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.node.ObjectNode;
import io.swagger.v3.oas.annotations.Hidden;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.media.ArraySchema;
import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.servlet.http.HttpServletRequest;
import lombok.RequiredArgsConstructor;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.http.HttpStatus;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;
import com.sconnect.common.util.JacksonUtil;
import com.sconnect.rule.engine.api.MailService;
import com.sconnect.server.common.data.EntityType;
import com.sconnect.server.common.data.StringUtils;
import com.sconnect.server.common.data.User;
import com.sconnect.server.common.data.UserActivationLink;
import com.sconnect.server.common.data.UserEmailInfo;
import com.sconnect.server.common.data.UserInfo;
import com.sconnect.server.common.data.alarm.Alarm;
import com.sconnect.server.common.data.exception.SconnectErrorCode;
import com.sconnect.server.common.data.exception.SconnectException;
import com.sconnect.server.common.data.group.EntityGroup;
import com.sconnect.server.common.data.id.AlarmId;
import com.sconnect.server.common.data.id.CustomerId;
import com.sconnect.server.common.data.id.DashboardId;
import com.sconnect.server.common.data.id.EntityGroupId;
import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.common.data.id.UserId;
import com.sconnect.server.common.data.mobile.MobileSessionInfo;
import com.sconnect.server.common.data.page.PageData;
import com.sconnect.server.common.data.page.PageLink;
import com.sconnect.server.common.data.permission.MergedUserPermissions;
import com.sconnect.server.common.data.permission.Operation;
import com.sconnect.server.common.data.permission.Resource;
import com.sconnect.server.common.data.query.EntityDataPageLink;
import com.sconnect.server.common.data.query.EntityDataQuery;
import com.sconnect.server.common.data.query.EntityKey;
import com.sconnect.server.common.data.query.EntityTypeFilter;
import com.sconnect.server.common.data.query.TsValue;
import com.sconnect.server.common.data.security.Authority;
import com.sconnect.server.common.data.security.UserCredentials;
```

## 工具调用 · `bash`

调用 ID：`call_00_lf4oz0cgFqrlu7Yb20Le2932`

```text
{
  "description": "Find all saveUser call sites",
  "command": "cd app/deliverable/core/src; grep -rn \"\\.saveUser(\" --include=*.java application/src/main/java dao/src/main/java | grep -v \"userService.saveUser\\|UserService.java\" | head -20"
}
```

### 实际结果 · `bash` · `call_00_lf4oz0cgFqrlu7Yb20Le2932`

```text
application/src/main/java/com/sconnect/server/service/edge/rpc/processor/user/BaseUserProcessor.java:75:                User savedUser = edgeCtx.getUserService().saveUser(tenantId, user, false);
```

## 工具调用 · `bash`

调用 ID：`call_01_aWxf9WGyCQ32M18H7IUD0139`

```text
{
  "description": "Read activation link endpoint and web auth helpers",
  "command": "cd app/deliverable/core/src; sed -n '315,345p' application/src/main/java/com/sconnect/server/controller/UserController.java; echo ---; sed -n '1,120p' ../../webconsole/src/apps/console/src/store/auth.ts"
}
```

### 实际结果 · `bash` · `call_01_aWxf9WGyCQ32M18H7IUD0139`

```text
    @GetMapping(value = "/user/{userId}/activationLink", produces = "text/plain")
    public String getActivationLink(@Parameter(description = USER_ID_PARAM_DESCRIPTION)
                                    @PathVariable(USER_ID) String strUserId,
                                    HttpServletRequest request) throws SconnectException {
        return getActivationLinkInfo(strUserId, request).value();
    }

    @ApiOperation(value = "Get activation link info (getActivationLinkInfo)",
            notes = "Get the activation link info for the user. " +
                    "The base url for activation link is configurable in the general settings of system administrator. \n\n" + RBAC_READ_CHECK)
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @GetMapping(value = "/user/{userId}/activationLinkInfo")
    public UserActivationLink getActivationLinkInfo(@Parameter(description = USER_ID_PARAM_DESCRIPTION)
                                                    @PathVariable(USER_ID) String strUserId,
                                                    HttpServletRequest request) throws SconnectException {
        checkParameter(USER_ID, strUserId);
        UserId userId = new UserId(toUUID(strUserId));
        checkUserId(userId, Operation.READ);
        SecurityUser securityUser = getCurrentUser();
        return scUserService.getActivationLink(securityUser.getTenantId(), securityUser.getCustomerId(), securityUser.getAuthority(), userId, request);
    }

    @ApiOperation(value = "Delete User (deleteUser)",
            notes = "Deletes the User, it's credentials and all the relations (from and to the User). " +
                    "Referencing non-existing User Id will cause an error. \n\n" + RBAC_DELETE_CHECK)
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @DeleteMapping(value = "/user/{userId}")
    @ResponseStatus(value = HttpStatus.OK)
    public void deleteUser(
            @Parameter(description = USER_ID_PARAM_DESCRIPTION)
            @PathVariable(USER_ID) String strUserId) throws SconnectException {
---
import type { Recordable } from '@vben/types';

import type { LoginResponse } from '#/api/console/auth';

import { ref } from 'vue';
import { useRouter } from 'vue-router';

import { LOGIN_PATH } from '@vben/constants';
import { loadLocaleMessages } from '@vben/locales';
import { updatePreferences } from '@vben/preferences';
import { resetAllStores, useAccessStore, useUserStore } from '@vben/stores';

import { message, notification } from 'antdv-next';
import { defineStore } from 'pinia';

import { getUserInfoApi } from '#/api';
import { loginApi, logoutApi } from '#/api/console/auth';
import { getUserToken } from '#/api/console/user';
import { $t } from '#/locales';
import { resetRoutes } from '#/router';
import { getLoginRedirect, getTokenClaims } from '#/utils/auth';

import { useSystemStore } from './system';

export const useAuthStore = defineStore('auth', () => {
  const accessStore = useAccessStore();
  const userStore = useUserStore();
  const router = useRouter();
  const loginLoading = ref(false);
  // 会话重置时递增；异步请求返回后比较版本，防止旧账号的响应覆盖新会话。
  const sessionVersion = ref(0);
  // 2FA 临时凭据，仅存内存，不写入正式登录令牌；认证完成或取消后清除。
  // PRE_VERIFICATION_TOKEN 表示待验证，MFA_CONFIGURATION_TOKEN 表示待绑定认证方式。
  const challenge = ref<{ token: string; scope: string }>();

  async function fetchUserInfo() {
    const version = sessionVersion.value;
    const userInfo = await getUserInfoApi();
    if (version !== sessionVersion.value) {
      throw new Error('Session changed');
    }
    const lang = userInfo.scUser.additionalInfo?.lang;
    const browserLocale = navigator.language.toLowerCase().startsWith('zh')
      ? 'zh_CN'
      : 'en_US';
    const locale = lang === 'zh_CN' || lang === 'en_US' ? lang : browserLocale;
    await loadLocaleMessages(locale);
    if (version !== sessionVersion.value) {
      throw new Error('Session changed');
    }
    updatePreferences({ app: { locale } });
    await useSystemStore().loadSystemParams();
    if (version !== sessionVersion.value) {
      throw new Error('Session changed');
    }
    userStore.setUserInfo(userInfo);
    accessStore.setAccessCodes(userInfo.roles ?? []);
    return userInfo;
  }

  /** 登录、账号激活与用户切换共用会话初始化，清理上一个用户的路由和缓存。 */
  async function loginWithToken(pair: LoginResponse) {
    const claims = getTokenClaims(pair.token);
    const scope = claims.scopes[0];
    const restricted =
      scope === 'PRE_VERIFICATION_TOKEN' || scope === 'MFA_CONFIGURATION_TOKEN';
    if (
      !scope ||
      claims.exp * 1000 <= Date.now() ||
      (pair.scope && pair.scope !== scope) ||
      (!restricted &&
        (!pair.refreshToken ||
          !['CUSTOMER_USER', 'SIMULATION_ENGINEER', 'SYS_ADMIN', 'TENANT_ADMIN'].includes(scope)))
    )
      throw new Error($t('authentication.session.invalid'));
    resetRoutes();
    resetAllStores();
    if (restricted) {
      challenge.value = { token: pair.token, scope };
      return null;
    }
    const version = sessionVersion.value;
    loginLoading.value = true;
    try {
      accessStore.setAccessToken(pair.token);
      accessStore.setRefreshToken(pair.refreshToken ?? '');
      const userInfo = await fetchUserInfo();
      accessStore.setLoginExpired(false);
      return userInfo;
    } catch (error) {
      if (version === sessionVersion.value) {
        resetRoutes();
        resetAllStores();
      }
      throw error;
    } finally {
      if (version === sessionVersion.value) loginLoading.value = false;
    }
  }

  async function completeLogin(pair: LoginResponse) {
    const expired = accessStore.loginExpired;
    const redirect = router.currentRoute.value.query.redirect;
    const userInfo = await loginWithToken(pair);
    if (!userInfo) {
      await router.replace({
        path: '/auth/two-factor',
        query: {
          redirect: typeof redirect === 'string' ? redirect : undefined,
        },
      });
      return;
    }
    await router.replace(
      getLoginRedirect(
        expired ? undefined : redirect,
        userInfo.homePath || '/home',
      ),
    );
    notification.success({
```

## 工具调用 · `bash`

调用 ID：`call_00_rAYfgf7nbSSlLyYaXwoe2175`

```text
{
  "description": "Inspect frontend user info API",
  "command": "cd app/deliverable/webconsole/src/apps/console/src; grep -rn \"getUserInfoApi\" --include=*.ts api/index.ts api/console/*.ts | head; grep -rn \"getUserInfoApi\" -A 25 api/index.ts | head -40"
}
```

### 实际结果 · `bash` · `call_00_rAYfgf7nbSSlLyYaXwoe2175`

```text
(no output)
```

## 工具调用 · `bash`

调用 ID：`call_01_vvzSUU4mmKcIC30GMwQz6756`

```text
{
  "description": "Check system params authorization",
  "command": "cd app/deliverable/core/src; grep -rn \"class SystemParamsController\\|@PreAuthorize\\|@GetMapping\" application/src/main/java/com/sconnect/server/controller/SystemParamsController.java 2>/dev/null | head; grep -rln \"system/params\" --include=*.java application/src/main/java/com/sconnect/server/controller | head"
}
```

### 实际结果 · `bash` · `call_01_vvzSUU4mmKcIC30GMwQz6756`

```text
application/src/main/java/com/sconnect/server/controller/SystemInfoController.java
```

## 工具调用 · `bash`

调用 ID：`call_00_loUqzE5RE1mAEmxZ4OFx3592`

```text
{
  "description": "Locate getUserInfoApi definition",
  "command": "cd app/deliverable/webconsole/src/apps/console/src; grep -rn \"getUserInfoApi\" --include=*.ts api | head; echo ---; grep -rn \"export.*getUserInfoApi\" -A 20 api/index.ts 2>/dev/null | head -40; ls api | head"
}
```

### 实际结果 · `bash` · `call_00_loUqzE5RE1mAEmxZ4OFx3592`

```text
api/core/user.ts:13:export async function getUserInfoApi(): Promise<ScUserInfo> {
---
client.ts
console
core
generated
index.ts
request.ts
```

## 工具调用 · `bash`

调用 ID：`call_01_lNmnIjcDp84raHXV2Vqx3371`

```text
{
  "description": "Check system params endpoint auth",
  "command": "cd app/deliverable/core/src; grep -n \"params\\|PreAuthorize\" application/src/main/java/com/sconnect/server/controller/SystemInfoController.java | head -20"
}
```

### 实际结果 · `bash` · `call_01_lNmnIjcDp84raHXV2Vqx3371`

```text
16:import org.springframework.security.access.prepost.PreAuthorize;
58: * UI parameters do not, because the console calls {@code /api/system/params} on every
130:    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
147:    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
148:    @RequestMapping(value = "/system/params", method = RequestMethod.GET)
```

## 工具调用 · `bash`

调用 ID：`call_00_Log3Un19cHgrqVX2z98F8445`

```text
{
  "description": "Read frontend user info API and auth user endpoint",
  "command": "cd app/deliverable/webconsole/src/apps/console/src; sed -n '1,40p' api/core/user.ts; echo ---; grep -rn \"loadSystemParams\" -A 12 store/system.ts | head -30"
}
```

### 实际结果 · `bash` · `call_00_Log3Un19cHgrqVX2z98F8445`

```text
import type { UserInfo } from '@vben/types';

import type { ScUser } from '#/types/console';

import { requestClient } from '#/api/request';

/** 携带 SConnect 原始用户实体的 UserInfo */
export type ScUserInfo = UserInfo & { scUser: ScUser };

/**
 * 获取当前登录用户(GET /api/auth/user),并映射为 vben UserInfo
 */
export async function getUserInfoApi(): Promise<ScUserInfo> {
  const user = await requestClient.get<ScUser>('/auth/user');
  const realName =
    [user.firstName, user.lastName].filter(Boolean).join(' ') ||
    user.name ||
    user.email;
  return {
    avatar: user.additionalInfo?.avatar ?? '',
    desc: user.additionalInfo?.description ?? '',
    homePath: '/home',
    realName,
    roles: [user.authority],
    scUser: user,
    token: '',
    userId: user.id?.id ?? '',
    username: user.email,
  };
}
---
store/system.ts:15:  function loadSystemParams(): Promise<void> {
store/system.ts-16-    if (loaded.value) return Promise.resolve();
store/system.ts-17-    if (pending) return pending;
store/system.ts-18-
store/system.ts-19-    const current = session;
store/system.ts-20-    pending = getSystemParams()
store/system.ts-21-      .then((params) => {
store/system.ts-22-        if (current === session) systemParams.value = params;
store/system.ts-23-      })
store/system.ts-24-      .catch(() => {
store/system.ts-25-        // 与 ui-ngx 一致：系统参数不可用时仍允许完成认证。
store/system.ts-26-      })
store/system.ts-27-      .finally(() => {
--
store/system.ts:43:  return { $reset, loaded, loadSystemParams, systemParams };
store/system.ts-44-});
```

## 工具调用 · `bash`

调用 ID：`call_01_rNBQSZqBW6Dh9Tup5Z680700`

```text
{
  "description": "Check user controller read endpoints auth",
  "command": "cd app/deliverable/core/src; sed -n '125,160p' application/src/main/java/com/sconnect/server/controller/SystemInfoController.java; echo ---; sed -n '125,150p' application/src/main/java/com/sconnect/server/controller/UserController.java"
}
```

### 实际结果 · `bash` · `call_01_rNBQSZqBW6Dh9Tup5Z680700`

```text
        JsonNode info = buildInfoObject();
        log.info("System build info: {}", info);
    }

    @Hidden
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @RequestMapping(value = "/system/info", method = RequestMethod.GET)
    @ResponseBody
    public JsonNode getSystemVersionInfo() {
        return buildInfoObject();
    }

    @Hidden
    @RequestMapping(value = "/noauth/system/development", method = RequestMethod.GET)
    @ResponseBody
    public Boolean isDevelopment() {
        return environment.acceptsProfiles(Profiles.of("dev"));
    }

    @ApiOperation(value = "Get System Params (getSystemParams)",
            notes = "Returns the UI parameters of the current user: token access, fullscreen mode, " +
                    "the default dashboard and the other flags the console needs at login.")
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @RequestMapping(value = "/system/params", method = RequestMethod.GET)
    @ResponseBody
    public SystemParams getSystemParams() throws SconnectException {
        SystemParams systemParams = new SystemParams();
        SecurityUser currentUser = getCurrentUser();
        TenantId tenantId = currentUser.getTenantId();
        CustomerId customerId = currentUser.getCustomerId();
        MergedUserPermissions mergedUserPermissions = currentUser.getUserPermissions();
        systemParams.setUserTokenAccessEnabled(userTokenAccessEnabled);
        boolean forceFullscreen = isForceFullscreen(currentUser);
        if (forceFullscreen && (currentUser.isTenantAdmin() || currentUser.isCustomerUser())) {
            PageLink pageLink = new PageLink(100);
            PageData<DashboardInfo> dashboardsPageData = entityService.findUserEntities(tenantId, customerId, mergedUserPermissions, EntityType.DASHBOARD,
---
    private boolean userTokenAccessEnabled;

    private final MailService mailService;
    private final UserPermissionsService userPermissionsService;
    private final JwtTokenFactory tokenFactory;
    private final ApplicationEventPublisher eventPublisher;
    private final ScUserService scUserService;
    private final EntityQueryService entityQueryService;
    private final EntityService entityService;

    @ApiOperation(value = "Get User (getUserById)",
            notes = "Fetch the User object based on the provided User Id. " +
                    "If the user has the authority of 'SYS_ADMIN', the server does not perform additional checks. " +
                    "If the user has the authority of 'TENANT_ADMIN', the server checks that the requested user is owned by the same tenant. " +
                    "If the user has the authority of 'CUSTOMER_USER', the server checks that the requested user is owned by the same customer.\n\n" + RBAC_READ_CHECK)
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @GetMapping(value = "/user/{userId}")
    public User getUserById(
            @Parameter(description = USER_ID_PARAM_DESCRIPTION)
            @PathVariable(USER_ID) String strUserId) throws SconnectException {
        checkParameter(USER_ID, strUserId);
        UserId userId = new UserId(toUUID(strUserId));
        User user = checkUserId(userId, Operation.READ);
        checkUserInfo(user);
        return user;
    }
```

## 工具调用 · `bash`

调用 ID：`call_00_M0LWHXNKGtfjPDWLvwle6603`

```text
{
  "description": "Check isNullUid and validator callers",
  "command": "cd app/deliverable/core/src; grep -n \"isNullUid\" -A 4 common/data/src/main/java/com/sconnect/server/common/data/id/TenantId.java common/data/src/main/java/com/sconnect/server/common/data/id/CustomerId.java common/data/src/main/java/com/sconnect/server/common/data/id/UUIDBased.java 2>/dev/null | head -30; echo ---; grep -rn \"userValidator.validate\" --include=*.java . | head"
}
```

### 实际结果 · `bash` · `call_00_M0LWHXNKGtfjPDWLvwle6603`

```text
---
./dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:225:            oldUser = userValidator.validate(user, candidate -> candidate.getAuthority() == Authority.SIMULATION_ENGINEER
./application/src/main/java/com/sconnect/server/service/edge/rpc/processor/user/BaseUserProcessor.java:69:                userValidator.validate(user, User::getTenantId);
```

## 工具调用 · `bash`

调用 ID：`call_01_eKkePLTIe801zBlAzugu9364`

```text
{
  "description": "Check impersonation authorization rules",
  "command": "cd app/deliverable/core/src; grep -n \"Operation.IMPERSONATE\\|IMPERSONATE\" -B 3 -A 25 application/src/main/java/com/sconnect/server/controller/BaseController.java | head -80"
}
```

### 实际结果 · `bash` · `call_01_eKkePLTIe801zBlAzugu9364`

```text
(no output)
```

## 工具调用 · `bash`

调用 ID：`call_00_nuA0VJuaMxyyvVYxTww69605`

```text
{
  "description": "Locate isNullUid implementations",
  "command": "cd app/deliverable/core/src; grep -rn \"isNullUid\" --include=*.java common/data/src/main/java/com/sconnect/server/common/data/id/ | head"
}
```

### 实际结果 · `bash` · `call_00_nuA0VJuaMxyyvVYxTww69605`

```text
common/data/src/main/java/com/sconnect/server/common/data/id/EntityId.java:87:    default boolean isNullUid() {
```

## 工具调用 · `bash`

调用 ID：`call_01_D4TySS5JhMAIhk49DRvN5330`

```text
{
  "description": "Find impersonation checks",
  "command": "cd app/deliverable/core/src; grep -rn \"IMPERSONATE\" --include=*.java application/src/main/java/com/sconnect/server/controller/BaseController.java application/src/main/java/com/sconnect/server/service/security/AccessValidator.java | head -20"
}
```

### 实际结果 · `bash` · `call_01_D4TySS5JhMAIhk49DRvN5330`

```text
(no output)
```

## 工具调用 · `bash`

调用 ID：`call_00_ITByRLWYNgZhMv1g8zTL3240`

```text
{
  "description": "Read checkUserId logic",
  "command": "cd app/deliverable/core/src; grep -n \"checkUserId(\" -A 30 application/src/main/java/com/sconnect/server/controller/BaseController.java | head -50"
}
```

### 实际结果 · `bash` · `call_00_ITByRLWYNgZhMv1g8zTL3240`

```text
853:    User checkUserId(UserId userId, Operation operation) throws SconnectException {
854-        try {
855-            validateId(userId, id -> "Incorrect userId " + id);
856-            User user = userService.findUserById(getCurrentUser().getTenantId(), userId);
857-            checkNotNull(user, "User with id [" + userId + "] is not found");
858-            if (operation != Operation.READ || !getCurrentUser().getId().equals(userId)) {
859-                accessControlService.checkPermission(getCurrentUser(), Resource.USER, operation, userId, user);
860-            }
861-            return user;
862-        } catch (Exception e) {
863-            throw handleException(e, false);
864-        }
865-    }
866-
867-    UserInfo checkUserInfoId(UserId userId, Operation operation) throws SconnectException {
868-        try {
869-            validateId(userId, id -> "Incorrect userId " + id);
870-            UserInfo user = userService.findUserInfoById(getCurrentUser().getTenantId(), userId);
871-            checkNotNull(user, "User with id [" + userId + "] is not found");
872-            if (operation != Operation.READ || !getCurrentUser().getId().equals(userId)) {
873-                accessControlService.checkPermission(getCurrentUser(), Resource.USER, operation, userId, user);
874-            }
875-            return user;
876-        } catch (Exception e) {
877-            throw handleException(e, false);
878-        }
879-    }
880-
881-    protected UserId checkAssigneeId(String assigneeId) throws SconnectException {
882-        UserId assigneeUserId = null;
883-        if (assigneeId != null) {
--
885:            checkUserId(assigneeUserId, Operation.READ);
886-        }
887-        return assigneeUserId;
888-    }
889-
890-    protected <I extends EntityId, T extends GroupEntity<I>> T saveGroupEntity(T entity, String strEntityGroupId,
891-                                                                               ScBiFunction<T, EntityGroup, T> saveEntityFunction) throws SconnectException {
892-        return saveGroupEntity(entity, strEntityGroupId, null,
893-                (t, entityGroups) -> saveEntityFunction.apply(t, entityGroups != null && !entityGroups.isEmpty() ? entityGroups.get(0) : null));
894-    }
895-
896-    protected <I extends EntityId, T extends GroupEntity<I>> T saveGroupEntity(T entity, String strEntityGroupId, String[] strEntityGroupIds,
897-                                                                               ScBiFunction<T, List<EntityGroup>, T> saveEntityFunction) throws SconnectException {
898-        try {
899-            entity.setTenantId(getCurrentUser().getTenantId());
900-
901-            List<EntityGroupId> entityGroupIds = new ArrayList<>();
902-            List<EntityGroup> entityGroups = new ArrayList<>();
```

## 工具调用 · `bash`

调用 ID：`call_00_j54hNngOd2TtdTkmAPAw6780`

```text
{
  "description": "List all saveUser call sites",
  "command": "cd app/deliverable/core/src; grep -rn \"saveUser(\" --include=*.java --exclude-dir=test . | grep -v \"public User saveUser\\|User saveUser(TenantId\\|UserService.java\\|userService.saveUser(tenantId, scUser)\" | head -20"
}
```

### 实际结果 · `bash` · `call_00_j54hNngOd2TtdTkmAPAw6780`

```text
./rest-client/src/main/java/com/sconnect/rest/client/RestClient.java:2802:        return saveUser(user, sendActivationMail, null);
./dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:206:        return saveUser(user.getTenantId(), user, false); // not validating because validator forbids authority change
./dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java:212:        return saveUser(tenantId, user, true);
./application/src/main/java/com/sconnect/server/controller/SignUpController.java:403:        user = userService.saveUser(tenantId, user);
./application/src/main/java/com/sconnect/server/controller/SignUpController.java:448:        user = userService.saveUser(securityUser.getTenantId(), user);
./application/src/main/java/com/sconnect/server/controller/SignUpController.java:475:        user = userService.saveUser(securityUser.getTenantId(), user);
./application/src/main/java/com/sconnect/server/controller/SignUpController.java:614:        return checkNotNull(userService.saveUser(savedCustomer.getTenantId(), user));
./application/src/main/java/com/sconnect/server/service/security/auth/oauth2/AbstractOAuth2ClientMapper.java:201:                    user = userService.saveUser(tenantId, user);
./application/src/main/java/com/sconnect/server/service/setup/SetupDataService.java:374:        user = userService.saveUser(tenantId, user);
./application/src/main/java/com/sconnect/server/service/solutions/DefaultSolutionService.java:1440:                    userService.saveUser(ctx.getTenantId(), user);
./application/src/main/java/com/sconnect/server/service/solutions/DefaultSolutionService.java:1483:                user = userService.saveUser(ctx.getTenantId(), user);
./application/src/main/java/com/sconnect/server/service/edge/rpc/processor/user/BaseUserProcessor.java:75:                User savedUser = edgeCtx.getUserService().saveUser(tenantId, user, false);
./application/src/main/java/com/sconnect/server/service/sync/ie/importing/impl/UserImportService.java:87:        return userService.saveUser(ctx.getTenantId(), user);
```

## 工具调用 · `bash`

调用 ID：`call_01_cE7lW8UQbK0k9l7eFYlj4475`

```text
{
  "description": "Review sprint1 doc roles and plan refs",
  "command": "cd app/deliverable/core/src; grep -rn \"SIMULATION_ENGINEER\\|simulation\" docs/team-plan/03-backend.md 2>/dev/null | head; grep -n \"SIMULATION_ENGINEER\\|工程师\\|engineer\" ../../../../docs/team-plan/03-backend.md 2>/dev/null | head -20"
}
```

### 实际结果 · `bash` · `call_01_cE7lW8UQbK0k9l7eFYlj4475`

```text
5:负责在SConnect core中实现仿真工程师角色、服务端权限检查、仿真调用接口、租户隔离及历史持久化。所有用户请求经core认证、校验和处理。
20:2. 提交仿真工程师角色的创建、分配、登录及权限方案，由组长确认。
36:- 支持创建或分配仿真工程师角色，并验证实际登录与运行权限。
84:1. 仿真工程师可登录并运行，无效令牌及未登录请求被拒绝。
```

## 工具调用 · `bash`

调用 ID：`call_00_N1wcIWn6iopYrJdxuP5e0223`

```text
{
  "description": "Read backend plan role requirements",
  "command": "cd \"/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab\"; sed -n '1,110p' docs/team-plan/03-backend.md"
}
```

### 实际结果 · `bash` · `call_00_N1wcIWn6iopYrJdxuP5e0223`

```text
# 同学2任务书：角色权限、核心接口与历史记录

## 1. 职责与交付成果

负责在SConnect core中实现仿真工程师角色、服务端权限检查、仿真调用接口、租户隔离及历史持久化。所有用户请求经core认证、校验和处理。

提交成果包括角色及权限实现、接口代码、数据库迁移、模块测试、账号配置说明、接口说明、配置项和运行记录。

## 2. 开发范围与现有条件

主要维护app/deliverable/core/内相关controller、service、DAO、权限逻辑及迁移文件，遵循现有工程约定。

角色调查入口为src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java。实际实现需覆盖用户保存、身份令牌、权限检查及前端权限信息，不限于枚举修改。

计算由同学1负责，页面由同学3负责，根部署由同学5负责。生成API客户端或契约文件前，应确认现有生成流程和唯一维护人，避免手工修改后被生成流程覆盖。

## 3. 启动任务：12月10日

1. 调查现有角色、用户、令牌、租户上下文和权限拦截，提交涉及文件及变更方案。
2. 提交仿真工程师角色的创建、分配、登录及权限方案，由组长确认。
3. 提交core接口草案，与同学1、3、4核对请求、结果、状态和权限矩阵。
4. 使用模拟下游服务建立客户端及权限模块测试，支持与仿真服务并行开发。

角色方案须在真实账号和服务端生效。仅隐藏菜单或使用系统管理员账号不满足新增角色要求。角色链变更范围超出预期时，应及时提交影响分析。

## 4. Sprint任务安排

|阶段|实施内容|提交成果|截止节点|
|---|---|---|---|
|Sprint 1|角色分配与登录、运行接口、内部客户端、参数及异常处理|角色和接口实现、模块测试、账号操作说明|12/12真实调用；12/14阶段提交|
|Sprint 2|参数扩展、历史迁移、列表与详情、租户隔离|历史模型及接口、迁移、隔离测试|12/17集成；12/19阶段提交|
|Sprint 3|权限兼容、迁移复验、安全及回归缺陷修复|最终后端、配置与迁移说明、测试结果|12/23完成|

### 4.1 Sprint 1实施要求

- 支持创建或分配仿真工程师角色，并验证实际登录与运行权限。
- 在服务端校验身份、权限、租户和参数；用户及租户信息取自认证上下文。
- 通过内部客户端调用真实仿真服务，设置明确超时。
- 映射计算失败、服务异常和超时，不将失败转换为业务成功。
- 限制面向用户的错误信息，不泄露内部地址凭证或异常栈。
- 完成正常角色、无效身份、无权限、非法参数和下游故障测试。

### 4.2 Sprint 2实施要求

- 接入倍率和结果对照，保证core与仿真服务的边界一致。
- 设计历史记录字段：运行标识、所属租户及用户、算例、输入、时间、状态、结果或错误摘要。
- 明确失败记录保存规则、数据大小限制、重复提交行为及时间口径。
- 使用工程既有迁移机制创建表和索引，提供分页列表及详情。
- 列表和详情均校验归属；拒绝跨租户ID访问和请求字段伪造。
- 验证普通账号访问、历史排序、分页、失败状态及迁移结果。

### 4.3 Sprint 3实施要求

- 修复功能、安全和故障测试发现的问题，验证上一轮数据升级。
- 回归既有管理员登录及受角色变更影响的用户流程。
- 配合同学5完成空环境及升级环境复现，提交配置、错误定义和限制说明。

## 5. 接口与权限材料

core接口说明须包含路径、方法、输入、输出、状态及错误码、权限、分页、请求限制和超时。第一轮提交正常及拒绝样例，第二轮补充历史列表和详情。

权限矩阵须明确角色分配者、运行者及历史查询者。管理员是否具有运行权限或跨用户查询权限须单独确认。前端显示和服务端鉴权使用一致定义。

账号和租户测试须使用真实身份令牌；仅模拟role字符串不足以证明完整权限链有效。令牌和密码不得进入公开记录。

## 6. PR安排与依赖

|PR代号|提交内容|前置条件|并行安排|
|---|---|---|---|
|B1-a|角色、权限链及测试|组长确认角色方案及G0权限矩阵|可与服务、页面及原版测试并行|
|B1-b|运行接口、内部客户端、参数及异常处理|G0；真实验收需S1服务|模块测试可先使用模拟下游|
|B2-a|历史迁移、DAO、service及模块测试|第二轮历史定义|页面按共同定义开发|
|B2-b|参数、历史接口及隔离测试|B2-a及真实参数服务|同学4提前编写系统用例|
|B3|缺陷修复、兼容测试及最终说明|候选版本与缺陷单|按问题分别提交|

紧密关联且能够共同测试的改动可合并提交。前置PR未合并时须注明分支关系。全部PR由组长审核。

## 7. 验证要求

本成员负责模块测试，同学4负责独立系统验证，同学5负责非功能安全报告。允许引用相同证据，但须保持用例、版本和结论一致。

最低验证范围：

1. 仿真工程师可登录并运行，无效令牌及未登录请求被拒绝。
2. 普通账号直接调用运行及历史接口被拒绝。
3. 正常与边界参数处理一致，下游故障和超时返回约定错误。
4. 两个租户分别生成数据，列表、详情及伪造字段均不能导致跨租户访问。
5. 历史输入、时间、状态和结果对应，排序与分页符合定义。
6. 既有登录及相关用户流程可用，迁移在空环境和上一轮环境验证。

PR写明实际模块测试命令、环境和结果。deploy/environment.ps1 build默认跳过测试，构建成功不得计为测试通过。运行中的core来自Linux卷，宿主源码变更后按deploy指南执行stop、sync、build、up，再进行系统验证。

## 8. 提交与协作要求

向同学3提供接口和账号角色准备步骤；向同学4提供权限矩阵、测试数据准备与迁移状态；向同学5提供配置键、内部网络要求及迁移步骤。组长接收阶段结论、PR和证据链接。

验收条件：

- 角色在真实身份链及服务端生效，既有角色保持兼容。
- core实际调用仿真服务，无前端访问内部服务的旁路。
- 参数、异常、权限和租户隔离测试完成。
- 数据库变更可通过正式迁移复现，无遗漏手工SQL。
- 配置、接口和操作说明完整，原始记录与实际提交一致。
- 无未经协调的锁文件或生成文件变更，无凭证泄露及原始资料修改。
```

## 工具调用 · `bash`

调用 ID：`call_00_TTlyOdv1jrPyZUDeRwBj9583`

```text
{
  "description": "Check self-registration and imports role handling",
  "command": "cd app/deliverable/core/src; grep -rn \"setAuthority\" --include=*.java application/src/main/java/com/sconnect/server/controller/SignUpController.java application/src/main/java/com/sconnect/server/service/security/auth/oauth2/AbstractOAuth2ClientMapper.java application/src/main/java/com/sconnect/server/service/sync/ie/importing/impl/UserImportService.java | head -20; echo ---; sed -n '60,95p' application/src/main/java/com/sconnect/server/service/sync/ie/importing/impl/UserImportService.java"
}
```

### 实际结果 · `bash` · `call_00_TTlyOdv1jrPyZUDeRwBj9583`

```text
application/src/main/java/com/sconnect/server/controller/SignUpController.java:596:        user.setAuthority(Authority.CUSTOMER_USER);
application/src/main/java/com/sconnect/server/service/security/auth/oauth2/AbstractOAuth2ClientMapper.java:143:                    user.setAuthority(customerId != null && !customerId.isNullUid() ? Authority.CUSTOMER_USER : Authority.TENANT_ADMIN);
---
        if (additionalInfo == null || !additionalInfo.isObject()) {
            return;
        }
        JsonNode node = additionalInfo.get(key);
        if (node == null || !node.isTextual()) {
            return;
        }
        UUID externalUuid;
        try {
            externalUuid = UUID.fromString(node.asText());
        } catch (IllegalArgumentException e) {
            return;
        }
        DashboardId internalId = idProvider.getInternalId(new DashboardId(externalUuid), ctx.isFinalImportAttempt());
        if (internalId == null) {
            return;
        }
        ((ObjectNode) additionalInfo).put(key, internalId.getId().toString());
    }

    @Override
    protected User deepCopy(User user) {
        return new User(user);
    }

    @Override
    protected User saveOrUpdate(EntitiesImportCtx ctx, User user, EntityExportData.UserExportData exportData, IdProvider idProvider, CompareResult compareResult) {
        return userService.saveUser(ctx.getTenantId(), user);
    }

    @Override
    public EntityType getEntityType() {
        return EntityType.USER;
    }

}
```

## 工具调用 · `bash`

调用 ID：`call_01_fSr6QnM9hhIVynvO94U35151`

```text
{
  "description": "Inspect SecurityUser authority model",
  "command": "cd app/deliverable/core/src; grep -rn \"class SecurityUser\\|getId()\\|getTenantId()\\|isTenantAdmin\\|isCustomerUser\" application/src/main/java/com/sconnect/server/service/security/model/SecurityUser.java | head -20; echo ---; grep -n \"getAuthorities\" -A 12 application/src/main/java/com/sconnect/server/service/security/model/SecurityUser.java"
}
```

### 实际结果 · `bash` · `call_01_fSr6QnM9hhIVynvO94U35151`

```text
application/src/main/java/com/sconnect/server/service/security/model/SecurityUser.java:19:public class SecurityUser extends User {
---
50:    public Collection<GrantedAuthority> getAuthorities() {
51-        if (authorities == null) {
52-            authorities = Stream.of(SecurityUser.this.getAuthority())
53-                    .map(authority -> new SimpleGrantedAuthority(authority.name()))
54-                    .collect(Collectors.toList());
55-        }
56-        return authorities;
57-    }
58-
59-}
```

## 工具调用 · `bash`

调用 ID：`call_00_c7TLiHf82VnN4J7YBUAm7319`

```text
{
  "description": "Check authority persistence and code usage",
  "command": "cd app/deliverable/core/src; grep -rn \"getCode()\\|ordinal()\" --include=*.java common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java common/data/src/main/java/com/sconnect/server/common/data/User.java dao/src/main/java/com/sconnect/server/dao/sql/user/JpaUserDao.java 2>/dev/null | head; echo ---; grep -n \"authority\\|Enumerated\\|Column\" -A 2 common/data/src/main/java/com/sconnect/server/common/data/User.java | sed -n '1,40p'; echo ---; grep -rn \"authority\" dao/src/main/java/com/sconnect/server/dao/sql/user/JpaUserDao.java | head"
}
```

### 实际结果 · `bash` · `call_00_c7TLiHf82VnN4J7YBUAm7319`

```text
common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java:22:    public int getCode() {
---
39:    private Authority authority;
40-    @NoXss
41-    @Length(fieldName = "first name")
--
70:        this.authority = user.getAuthority();
71-        this.firstName = user.getFirstName();
72-        this.lastName = user.getLastName();
--
145:        return authority;
146-    }
147-
148:    public void setAuthority(Authority authority) {
149:        this.authority = authority;
150-    }
151-
--
225:        builder.append(", authority=");
226:        builder.append(authority);
227-        builder.append(", firstName=");
228-        builder.append(firstName);
---
dao/src/main/java/com/sconnect/server/dao/sql/user/JpaUserDao.java:205:    public PageData<User> findAllByAuthority(Authority authority, PageLink pageLink) {
dao/src/main/java/com/sconnect/server/dao/sql/user/JpaUserDao.java:206:        return DaoUtil.toPageData(userRepository.findAllByAuthority(authority, DaoUtil.toPageable(pageLink)));
dao/src/main/java/com/sconnect/server/dao/sql/user/JpaUserDao.java:210:    public boolean existsByAuthority(Authority authority) {
dao/src/main/java/com/sconnect/server/dao/sql/user/JpaUserDao.java:211:        return userRepository.existsByAuthority(authority);
dao/src/main/java/com/sconnect/server/dao/sql/user/JpaUserDao.java:215:    public PageData<User> findByAuthorityAndTenantsIds(Authority authority, List<TenantId> tenantsIds, PageLink pageLink) {
dao/src/main/java/com/sconnect/server/dao/sql/user/JpaUserDao.java:216:        return DaoUtil.toPageData(userRepository.findByAuthorityAndTenantIdIn(authority, DaoUtil.toUUIDs(tenantsIds), DaoUtil.toPageable(pageLink)));
dao/src/main/java/com/sconnect/server/dao/sql/user/JpaUserDao.java:220:    public PageData<User> findByAuthorityAndTenantProfilesIds(Authority authority, List<TenantProfileId> tenantProfilesIds, PageLink pageLink) {
dao/src/main/java/com/sconnect/server/dao/sql/user/JpaUserDao.java:221:        return DaoUtil.toPageData(userRepository.findByAuthorityAndTenantProfilesIds(authority, DaoUtil.toUUIDs(tenantProfilesIds),
```

## 工具调用 · `bash`

调用 ID：`call_00_neFM6VB4gWyhAZEY9vQC3993`

```text
{
  "description": "Check authority DB column mapping",
  "command": "cd app/deliverable/core/src; sed -n '28,44p' common/data/src/main/java/com/sconnect/server/common/data/User.java; echo ---; grep -rn \"authority\" dao/src/main/java/com/sconnect/server/dao/sql/user/UserEntity.java 2>/dev/null | head; grep -rln \"class JpaUserEntity\\|class UserEntity\" --include=*.java dao/src/main/java | head"
}
```

### 实际结果 · `bash` · `call_00_neFM6VB4gWyhAZEY9vQC3993`

```text
import static org.apache.commons.lang3.StringUtils.isNotEmpty;

@Schema
@EqualsAndHashCode(callSuper = true)
public class User extends BaseDataWithAdditionalInfo<UserId> implements GroupEntity<UserId>, NotificationRecipient, HasVersion, ExportableEntity<UserId> {

    private static final long serialVersionUID = 8250339805336035966L;

    private TenantId tenantId;
    private CustomerId customerId;
    private String email;
    private Authority authority;
    @NoXss
    @Length(fieldName = "first name")
    private String firstName;
    @NoXss
    @Length(fieldName = "last name")
---
dao/src/main/java/com/sconnect/server/dao/model/sql/UserEntity.java
```

## 工具调用 · `bash`

调用 ID：`call_01_mPReOvIlBPPKSrfgnt1B4407`

```text
{
  "description": "Check permissions map keyed by authority",
  "command": "cd app/deliverable/core/src; grep -rn \"Authority.values()\\|Map<Authority\\|EnumMap<Authority\" --include=*.java application/src/main/java common/data/src/main/java dao/src/main/java | head -20"
}
```

### 实际结果 · `bash` · `call_01_mPReOvIlBPPKSrfgnt1B4407`

```text
application/src/main/java/com/sconnect/server/service/install/lts/V4_3_1_5Migration.java:89:        Map<Authority, Map<Resource, Set<Operation>>> byAuthority =
application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java:33:    private final Map<Authority, Permissions> authorityPermissions = new HashMap<>();
application/src/main/java/com/sconnect/server/service/trendz/DefaultTrendzSyncService.java:373:        Map<Authority, Map<Resource, Set<Operation>>> permissions = new HashMap<>();
common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java:29:            for (Authority current : Authority.values()) {
common/data/src/main/java/com/sconnect/server/common/data/permission/Resource.java:80:    public static final Map<Authority, Set<Resource>> resourcesByAuthority = new HashMap<>();
common/data/src/main/java/com/sconnect/server/common/data/permission/AuthorityPermissionsInfo.java:23:    private Map<Authority, Map<Resource, Set<Operation>>> operationsByResource;
```

## 工具调用 · `bash`

调用 ID：`call_00_ImrZSuvVQwmyQwfvmi6K7277`

```text
{
  "description": "Inspect access control authority map",
  "command": "cd app/deliverable/core/src; sed -n '1,90p' application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java; echo ---; grep -n \"getPermissionChecker\" -A 25 application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java | tail -30"
}
```

### 实际结果 · `bash` · `call_00_ImrZSuvVQwmyQwfvmi6K7277`

```text
// SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
// SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
// SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
package com.sconnect.server.service.security.permission;

import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import com.sconnect.server.common.data.EntityType;
import com.sconnect.server.common.data.HasName;
import com.sconnect.server.common.data.TenantEntity;
import com.sconnect.server.common.data.exception.SconnectErrorCode;
import com.sconnect.server.common.data.exception.SconnectException;
import com.sconnect.server.common.data.group.EntityGroup;
import com.sconnect.server.common.data.group.EntityGroupInfo;
import com.sconnect.server.common.data.id.EntityGroupId;
import com.sconnect.server.common.data.id.EntityId;
import com.sconnect.server.common.data.menu.CustomMenuInfo;
import com.sconnect.server.common.data.permission.Operation;
import com.sconnect.server.common.data.permission.Resource;
import com.sconnect.server.common.data.security.Authority;
import com.sconnect.server.service.security.model.SecurityUser;

import java.util.HashMap;
import java.util.Map;
import java.util.Optional;

@Service
@Slf4j
public class DefaultAccessControlService implements AccessControlService {

    private static final String YOU_DON_T_HAVE_PERMISSION_TO_PERFORM_THIS_OPERATION = "You don't have permission to perform this operation!";

    private final Map<Authority, Permissions> authorityPermissions = new HashMap<>();

    public DefaultAccessControlService(SysAdminPermissions sysAdminPermissions,
                                       TenantAdminPermissions tenantAdminPermissions,
                                       CustomerUserPermissions customerUserPermissions,
                                       MfaConfigurationPermissions mfaConfigurationPermissions) {
        authorityPermissions.put(Authority.SYS_ADMIN, sysAdminPermissions);
        authorityPermissions.put(Authority.TENANT_ADMIN, tenantAdminPermissions);
        authorityPermissions.put(Authority.CUSTOMER_USER, customerUserPermissions);
        authorityPermissions.put(Authority.MFA_CONFIGURATION_TOKEN, mfaConfigurationPermissions);
    }

    @Override
    public void checkPermission(SecurityUser user, Resource resource, Operation operation) throws SconnectException {
        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), resource, true);
        if (!permissionChecker.hasPermission(user, resource, operation)) {
            genericOperationPermissionDenied(resource, operation);
        }
    }

    @Override
    public boolean hasPermission(SecurityUser user, Resource resource, Operation operation) throws SconnectException {
        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), resource, false);
        if (permissionChecker != null) {
            return permissionChecker.hasPermission(user, resource, operation);
        }
        return false;
    }

    @Override
    @SuppressWarnings("unchecked")
    public <I extends EntityId, T extends TenantEntity> void checkPermission(SecurityUser user, Resource resource,
                                                                             Operation operation, I entityId, T entity) throws SconnectException {
        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), resource, true);
        if (!permissionChecker.hasPermission(user, operation, entityId, entity)) {
            entityOperationPermissionDenied(resource, operation, entityId, entity);
        }
    }

    @Override
    @SuppressWarnings("unchecked")
    public <I extends EntityId, T extends TenantEntity> void checkPermission(SecurityUser user, Resource resource, Operation operation, I entityId, T entity, EntityGroupId entityGroupId) throws SconnectException {
        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), resource, true);
        if (!permissionChecker.hasPermission(user, operation, entityId, entity, entityGroupId)) {
            entityOperationPermissionDenied(resource, operation, entityId, entity);
        }
    }

    @Override
    @SuppressWarnings("unchecked")
    public <I extends EntityId, T extends TenantEntity> boolean hasPermission(SecurityUser user, Resource resource, Operation operation, I entityId, T entity) throws SconnectException {
        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), resource, false);
        if (permissionChecker != null) {
            return permissionChecker.hasPermission(user, operation, entityId, entity);
        }
        return false;
    }

---
138-            } else {
139-                return null;
140-            }
141-        }
142:        Optional<PermissionChecker> permissionChecker = permissions.getPermissionChecker(resource);
143-        if (permissionChecker.isEmpty()) {
144-            if (throwException) {
145-                permissionDenied();
146-            } else {
147-                return null;
148-            }
149-        }
150-        return permissionChecker.get();
151-    }
152-
153-    private void permissionDenied() throws SconnectException {
154-        throw new SconnectException(YOU_DON_T_HAVE_PERMISSION_TO_PERFORM_THIS_OPERATION,
155-                SconnectErrorCode.PERMISSION_DENIED);
156-    }
157-
158-    private void genericOperationPermissionDenied(Resource resource, Operation operation) throws SconnectException {
159-        throw new SconnectException("You don't have permission to perform '" + operation + "' operation with '" + resource + "' resource!",
160-                SconnectErrorCode.PERMISSION_DENIED);
161-    }
162-
163-    private <I extends EntityId, T extends TenantEntity> void entityOperationPermissionDenied(Resource resource, Operation operation, I entityId, T entity) throws SconnectException {
164-        EntityType entityType = entity != null ? entity.getEntityType() : entityId.getEntityType();
165-        String message = "You don't have permission to perform '" + operation + "' operation with " + entityType;
166-        if (entity instanceof HasName) {
167-            message += " '" + ((HasName) entity).getName() + "'";
```

## 工具调用 · `bash`

调用 ID：`call_01_Epm9NqtVO92bXYJcqqOO5164`

```text
{
  "description": "Check resourcesByAuthority usage",
  "command": "cd app/deliverable/core/src; sed -n '70,110p' common/data/src/main/java/com/sconnect/server/common/data/permission/Resource.java; grep -rn \"resourcesByAuthority\" --include=*.java application/src/main/java common/data/src/main/java dao/src/main/java | head"
}
```

### 实际结果 · `bash` · `call_01_Epm9NqtVO92bXYJcqqOO5164`

```text
    AI_MODEL(EntityType.AI_MODEL),
    AGENT(EntityType.AGENT),
    AGENT_APP_PROFILE(EntityType.AGENT_APP_PROFILE),
    AGENT_PROFILE(EntityType.AGENT_PROFILE),
    AI,
    API_KEY(EntityType.API_KEY);

    private static final Map<EntityType, Resource> groupResourceByGroupType = new HashMap<>();
    private static final Map<EntityType, Resource> resourceByEntityType = new HashMap<>();
    public static final Map<Resource, Set<Operation>> operationsByResource = new HashMap<>();
    public static final Map<Authority, Set<Resource>> resourcesByAuthority = new HashMap<>();

    static {
        groupResourceByGroupType.put(EntityType.CUSTOMER, CUSTOMER_GROUP);
        groupResourceByGroupType.put(EntityType.DEVICE, DEVICE_GROUP);
        groupResourceByGroupType.put(EntityType.ASSET, ASSET_GROUP);
        groupResourceByGroupType.put(EntityType.USER, USER_GROUP);
        groupResourceByGroupType.put(EntityType.ENTITY_VIEW, ENTITY_VIEW_GROUP);
        groupResourceByGroupType.put(EntityType.EDGE, EDGE_GROUP);
        groupResourceByGroupType.put(EntityType.DASHBOARD, DASHBOARD_GROUP);
        groupResourceByGroupType.put(EntityType.AGENT, AGENT_GROUP);

        for (EntityType entityType : EntityType.values()) {
            if (entityType.equals(EntityType.ENTITY_GROUP)) {
                continue;
            }
            for (Resource resource : Resource.values()) {
                if (resource.getEntityTypes().contains(entityType)) {
                    resourceByEntityType.put(entityType, resource);
                }
            }
        }

        operationsByResource.put(Resource.ALL, Set.of(Operation.values()));
        operationsByResource.put(Resource.PROFILE, Set.of(Operation.ALL, Operation.WRITE));
        operationsByResource.put(Resource.ADMIN_SETTINGS, Set.of(Operation.ALL, Operation.READ, Operation.WRITE));
        operationsByResource.put(Resource.OAUTH2_CLIENT, Operation.crudOperations);
        operationsByResource.put(Resource.DOMAIN, Operation.crudOperations);
        operationsByResource.put(Resource.MOBILE_APP, Operation.crudOperations);
        operationsByResource.put(Resource.MOBILE_APP_BUNDLE, Operation.crudOperations);
        operationsByResource.put(Resource.OAUTH2_CONFIGURATION_TEMPLATE, Operation.crudOperations);
application/src/main/java/com/sconnect/server/controller/UserPermissionsController.java:52:        Set<Resource> allowedResources = Resource.resourcesByAuthority.get(getCurrentUser().getAuthority());
common/data/src/main/java/com/sconnect/server/common/data/permission/Resource.java:80:    public static final Map<Authority, Set<Resource>> resourcesByAuthority = new HashMap<>();
common/data/src/main/java/com/sconnect/server/common/data/permission/Resource.java:168:        resourcesByAuthority.put(Authority.SYS_ADMIN, Set.of(
common/data/src/main/java/com/sconnect/server/common/data/permission/Resource.java:195:        resourcesByAuthority.put(Authority.TENANT_ADMIN, Set.of(
common/data/src/main/java/com/sconnect/server/common/data/permission/Resource.java:252:        resourcesByAuthority.put(Authority.CUSTOMER_USER, Set.of(
```

## 工具调用 · `bash`

调用 ID：`call_00_A0f0mkaYl49iqHlItq7T0276`

```text
{
  "description": "Read getPermissionChecker and permissions endpoint",
  "command": "cd app/deliverable/core/src; sed -n '115,152p' application/src/main/java/com/sconnect/server/service/security/permission/DefaultAccessControlService.java; echo ---; sed -n '30,70p' application/src/main/java/com/sconnect/server/controller/UserPermissionsController.java"
}
```

### 实际结果 · `bash` · `call_00_A0f0mkaYl49iqHlItq7T0276`

```text
    @Override
    public boolean hasEntityGroupPermission(SecurityUser user, Operation operation, EntityGroup entityGroup) throws SconnectException {
        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), Resource.groupResourceFromGroupType(entityGroup.getType()), false);
        if (permissionChecker != null) {
            return permissionChecker.hasEntityGroupPermission(user, operation, entityGroup);
        }
        return false;
    }

    @Override
    public boolean hasEntityGroupInfoPermission(SecurityUser user, Operation operation, EntityGroupInfo entityGroup) throws SconnectException {
        PermissionChecker permissionChecker = getPermissionChecker(user.getAuthority(), Resource.groupResourceFromGroupType(entityGroup.getType()), false);
        if (permissionChecker != null) {
            return permissionChecker.hasEntityGroupInfoPermission(user, operation, entityGroup);
        }
        return false;
    }

    private PermissionChecker getPermissionChecker(Authority authority, Resource resource, boolean throwException) throws SconnectException {
        Permissions permissions = authorityPermissions.get(authority);
        if (permissions == null) {
            if (throwException) {
                permissionDenied();
            } else {
                return null;
            }
        }
        Optional<PermissionChecker> permissionChecker = permissions.getPermissionChecker(resource);
        if (permissionChecker.isEmpty()) {
            if (throwException) {
                permissionDenied();
            } else {
                return null;
            }
        }
        return permissionChecker.get();
    }

---
import static com.sconnect.server.controller.ControllerConstants.ENTITY_TYPE_PARAM_DESCRIPTION;
import static com.sconnect.server.controller.ControllerConstants.OPERATION;
import static com.sconnect.server.controller.ControllerConstants.OPERATION_PARAM_DESCRIPTION;
import static com.sconnect.server.controller.ControllerConstants.PAGE_DATA_PARAMETERS;
import static com.sconnect.server.controller.ControllerConstants.RBAC_READ_CHECK;

@RestController
@ScCoreComponent
@RequestMapping("/api")
@Slf4j
public class UserPermissionsController extends BaseController {

    @ApiOperation(value = "Get Permissions (getAllowedPermissions)",
            notes = "Returns a complex object that describes:\n\n" +
                    " * all possible (both granted and not granted) permissions for the authority of the user (Tenant or Customer);\n" +
                    " * all granted permissions for the user;\n\n " +
                    "The result impacts UI behavior and hides certain UI elements if user has no permissions to invoke the related operations. " +
                    "Nevertheless, all API calls check the permissions each time they are executed on the server side." +
                    PAGE_DATA_PARAMETERS + "\n\n" + RBAC_READ_CHECK)
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @GetMapping(value = "/permissions/allowedPermissions")
    public AllowedPermissionsInfo getAllowedPermissions() throws SconnectException {
        Set<Resource> allowedResources = Resource.resourcesByAuthority.get(getCurrentUser().getAuthority());
        Map<Resource, Set<Operation>> operationsByResource = new HashMap<>();
        allowedResources.forEach(resource -> operationsByResource.put(resource, Resource.operationsByResource.get(resource)));
        return new AllowedPermissionsInfo(operationsByResource,
                Operation.allowedForGroupRoleOperations,
                Operation.allowedForGroupOwnerOnlyOperations,
                Operation.allowedForGroupOwnerOnlyGroupOperations,
                allowedResources, getCurrentUser().getUserPermissions(), getCurrentUser().getOwnerId());
    }

    @ApiOperation(value = "Check permission for specified entity (hasEntityPermission)",
            notes = "Returns true if the user has permission to perform the operation, and false otherwise.\n")
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @GetMapping(value = "/permission/{entityType}/{entityId}/{operation}")
    public boolean hasEntityPermission(
            @Parameter(description = ENTITY_TYPE_PARAM_DESCRIPTION, required = true, schema = @Schema(defaultValue = "DEVICE"))
            @PathVariable(ENTITY_TYPE) EntityType entityType,
            @Parameter(description = ENTITY_ID_PARAM_DESCRIPTION, required = true)
            @PathVariable(ENTITY_ID) String strEntityId,
```

## 工具调用 · `bash`

调用 ID：`call_00_oGJ5LT0GeoUKNMvAZ1Ck2071`

```text
{
  "description": "Check logout audit and refresh endpoint",
  "command": "cd app/deliverable/core/src; grep -n \"logLogoutAction\" -A 20 application/src/main/java/com/sconnect/server/controller/AuthController.java | head -40; echo ---; grep -rn \"REFRESH_TOKEN\\|getRefreshToken\\|refreshToken\" --include=*.java application/src/main/java/com/sconnect/server/controller/AuthController.java | head -20"
}
```

### 实际结果 · `bash` · `call_00_oGJ5LT0GeoUKNMvAZ1Ck2071`

```text
90:        logLogoutAction(request);
91-    }
92-
93-    @ApiOperation(value = "Change password for current User (changePassword)",
94-            notes = "Change the password for the User which credentials are used to perform this REST API call. Be aware that previously generated [JWT](https://jwt.io/) tokens will be still valid until they expire.")
95-    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
96-    @PostMapping(value = "/auth/changePassword")
97-    public JwtPair changePassword(@Parameter(description = "Change Password Request")
98-                                  @RequestBody ChangePasswordRequest changePasswordRequest) throws SconnectException {
99-        accessControlService.checkPermission(getCurrentUser(), Resource.PROFILE, Operation.WRITE);
100-        String currentPassword = changePasswordRequest.getCurrentPassword();
101-        String newPassword = changePasswordRequest.getNewPassword();
102-        SecurityUser securityUser = getCurrentUser();
103-        UserCredentials userCredentials = userService.findUserCredentialsByUserId(TenantId.SYS_TENANT_ID, securityUser.getId());
104-        if (!passwordEncoder.matches(currentPassword, userCredentials.getPassword())) {
105-            throw new SconnectException("Current password doesn't match!", SconnectErrorCode.BAD_REQUEST_PARAMS);
106-        }
107-        systemSecurityService.validatePassword(newPassword, userCredentials);
108-        if (passwordEncoder.matches(newPassword, userCredentials.getPassword())) {
109-            throw new SconnectException("New password should be different from existing!", SconnectErrorCode.BAD_REQUEST_PARAMS);
110-        }
--
279:    private void logLogoutAction(HttpServletRequest request) throws SconnectException {
280-        var user = getCurrentUser();
281-        systemSecurityService.logLoginAction(user, new RestAuthenticationDetails(request), ActionType.LOGOUT, null);
282-        eventPublisher.publishEvent(new UserSessionInvalidationEvent(user.getSessionId()));
283-    }
284-
285-}
---
```

## 工具调用 · `bash`

调用 ID：`call_01_nBnsBpkPamWfHdvsjCUw5053`

```text
{
  "description": "Check refresh token endpoint enforcement",
  "command": "cd app/deliverable/core/src; grep -rn \"Authority\\.CUSTOMER_USER\\|Authority\\.TENANT_ADMIN\\|Authority\\.SYS_ADMIN\" --include=*.java application/src/main/java/com/sconnect/server/service/security/auth/ application/src/main/java/com/sconnect/server/service/security/model/ common/data/src/main/java/com/sconnect/server/common/data/security/ 2>/dev/null | grep -v \"Authority.java\" | head -30"
}
```

### 实际结果 · `bash` · `call_01_nBnsBpkPamWfHdvsjCUw5053`

```text
application/src/main/java/com/sconnect/server/service/security/auth/oauth2/Oauth2AuthenticationSuccessHandler.java:119:        return this.systemSecurityService.getBaseUrl(Authority.SYS_ADMIN, TenantId.SYS_TENANT_ID, new CustomerId(EntityId.NULL_UUID), request);
application/src/main/java/com/sconnect/server/service/security/auth/oauth2/AbstractOAuth2ClientMapper.java:143:                    user.setAuthority(customerId != null && !customerId.isNullUid() ? Authority.CUSTOMER_USER : Authority.TENANT_ADMIN);
application/src/main/java/com/sconnect/server/service/security/auth/oauth2/Oauth2AuthenticationFailureHandler.java:52:            baseUrl = this.systemSecurityService.getBaseUrl(Authority.SYS_ADMIN, TenantId.SYS_TENANT_ID, new CustomerId(EntityId.NULL_UUID), request);
application/src/main/java/com/sconnect/server/service/security/auth/AbstractAuthenticationProvider.java:70:        user.setAuthority(Authority.CUSTOMER_USER);
application/src/main/java/com/sconnect/server/service/security/model/token/JwtTokenFactory.java:119:        } else if (authority == Authority.SYS_ADMIN) {
```

## 工具调用 · `bash`

调用 ID：`call_00_FrbaqsT8YzZz7hVhEuLo8350`

```text
{
  "description": "Inspect refresh token processing",
  "command": "cd app/deliverable/core/src; cat application/src/main/java/com/sconnect/server/service/security/auth/jwt/RefreshTokenProcessingFilter.java 2>/dev/null | sed -n '1,140p'; echo ---; grep -rn \"refresh\" application/src/main/java/com/sconnect/server/service/security/auth/jwt/JwtAuthenticationProvider.java | head -20"
}
```

### 实际结果 · `bash` · `call_00_FrbaqsT8YzZz7hVhEuLo8350`

```text
// SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
// SPDX-License-Identifier: Apache-2.0
package com.sconnect.server.service.security.auth.jwt;

import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.HttpMethod;
import org.springframework.security.authentication.AuthenticationServiceException;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.AuthenticationException;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.web.authentication.AbstractAuthenticationProcessingFilter;
import org.springframework.security.web.authentication.AuthenticationFailureHandler;
import org.springframework.security.web.authentication.AuthenticationSuccessHandler;
import com.sconnect.common.util.JacksonUtil;
import com.sconnect.server.common.data.StringUtils;
import com.sconnect.server.service.security.auth.RefreshAuthenticationToken;
import com.sconnect.server.service.security.exception.AuthMethodNotSupportedException;
import com.sconnect.server.service.security.model.token.RawAccessJwtToken;

import java.io.IOException;

@Slf4j
public class RefreshTokenProcessingFilter extends AbstractAuthenticationProcessingFilter {

    private final AuthenticationSuccessHandler successHandler;
    private final AuthenticationFailureHandler failureHandler;


    public RefreshTokenProcessingFilter(String defaultProcessUrl, AuthenticationSuccessHandler successHandler,
                                        AuthenticationFailureHandler failureHandler) {
        super(defaultProcessUrl);
        this.successHandler = successHandler;
        this.failureHandler = failureHandler;
    }

    @Override
    public Authentication attemptAuthentication(HttpServletRequest request, HttpServletResponse response) throws AuthenticationException {
        if (!HttpMethod.POST.name().equals(request.getMethod())) {
            if (log.isDebugEnabled()) {
                log.debug("Authentication method not supported. Request method: {}", request.getMethod());
            }
            throw new AuthMethodNotSupportedException("Authentication method not supported");
        }

        RefreshTokenRequest refreshTokenRequest;
        try {
            refreshTokenRequest = JacksonUtil.fromReader(request.getReader(), RefreshTokenRequest.class);
        } catch (Exception e) {
            throw new AuthenticationServiceException("Invalid refresh token request payload");
        }

        if (refreshTokenRequest == null || StringUtils.isBlank(refreshTokenRequest.refreshToken())) {
            throw new AuthenticationServiceException("Refresh token is not provided");
        }

        RawAccessJwtToken token = new RawAccessJwtToken(refreshTokenRequest.refreshToken());

        return this.getAuthenticationManager().authenticate(new RefreshAuthenticationToken(token));
    }

    @Override
    protected void successfulAuthentication(HttpServletRequest request, HttpServletResponse response, FilterChain chain,
                                            Authentication authResult) throws IOException, ServletException {
        successHandler.onAuthenticationSuccess(request, response, authResult);
    }

    @Override
    protected void unsuccessfulAuthentication(HttpServletRequest request, HttpServletResponse response,
                                              AuthenticationException failed) throws IOException, ServletException {
        SecurityContextHolder.clearContext();
        failureHandler.onAuthenticationFailure(request, response, failed);
    }

}
---
```

## 工具调用 · `bash`

调用 ID：`call_01_sLi9bg3nMVXyKKK45V833826`

```text
{
  "description": "Read JWT authentication provider",
  "command": "cd app/deliverable/core/src; sed -n '1,120p' application/src/main/java/com/sconnect/server/service/security/auth/jwt/JwtAuthenticationProvider.java"
}
```

### 实际结果 · `bash` · `call_01_sLi9bg3nMVXyKKK45V833826`

```text
// SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
// SPDX-License-Identifier: Apache-2.0
package com.sconnect.server.service.security.auth.jwt;

import lombok.RequiredArgsConstructor;
import org.apache.commons.lang3.StringUtils;
import org.springframework.security.authentication.AuthenticationProvider;
import org.springframework.security.authentication.BadCredentialsException;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.AuthenticationException;
import org.springframework.stereotype.Component;
import com.sconnect.server.service.security.auth.JwtAuthenticationToken;
import com.sconnect.server.service.security.auth.TokenOutdatingService;
import com.sconnect.server.service.security.exception.JwtExpiredTokenException;
import com.sconnect.server.service.security.model.SecurityUser;
import com.sconnect.server.service.security.model.token.JwtTokenFactory;
import com.sconnect.server.service.security.model.token.RawAccessJwtToken;

@Component
@RequiredArgsConstructor
public class JwtAuthenticationProvider implements AuthenticationProvider {

    private final JwtTokenFactory tokenFactory;
    private final TokenOutdatingService tokenOutdatingService;

    @Override
    public Authentication authenticate(Authentication authentication) throws AuthenticationException {
        RawAccessJwtToken rawAccessToken = (RawAccessJwtToken) authentication.getCredentials();
        SecurityUser securityUser = authenticate(rawAccessToken.token());
        return new JwtAuthenticationToken(securityUser);
    }

    public SecurityUser authenticate(String accessToken) throws AuthenticationException {
        if (StringUtils.isEmpty(accessToken)) {
            throw new BadCredentialsException("Token is invalid");
        }
        SecurityUser securityUser = tokenFactory.parseAccessJwtToken(accessToken);
        if (tokenOutdatingService.isOutdated(accessToken, securityUser.getId())) {
            throw new JwtExpiredTokenException("Token is outdated");
        }
        return securityUser;
    }

    @Override
    public boolean supports(Class<?> authentication) {
        return (JwtAuthenticationToken.class.isAssignableFrom(authentication));
    }

}
```

## 工具调用 · `bash`

调用 ID：`call_00_QEeyNa6bAZ83lyJyeW1x3917`

```text
{
  "description": "Inspect refresh token authentication provider",
  "command": "cd app/deliverable/core/src; grep -rln \"RefreshAuthenticationToken\" --include=*.java application/src/main/java | head; echo ---; grep -rn \"authenticateByUserId\\|parseRefreshToken\\|Authority\" --include=*.java application/src/main/java/com/sconnect/server/service/security/auth/RefreshTokenAuthenticationProvider.java 2>/dev/null | head -20"
}
```

### 实际结果 · `bash` · `call_00_QEeyNa6bAZ83lyJyeW1x3917`

```text
application/src/main/java/com/sconnect/server/service/security/auth/jwt/RefreshTokenProcessingFilter.java
application/src/main/java/com/sconnect/server/service/security/auth/jwt/RefreshTokenAuthenticationProvider.java
application/src/main/java/com/sconnect/server/service/security/auth/RefreshAuthenticationToken.java
---
```

## 工具调用 · `bash`

调用 ID：`call_00_ET_SsXOsaIM62BYHoM38Gay4748`

```text
{
  "description": "Read refresh token provider",
  "command": "cd app/deliverable/core/src; cat application/src/main/java/com/sconnect/server/service/security/auth/jwt/RefreshTokenAuthenticationProvider.java"
}
```

### 实际结果 · `bash` · `call_00_ET_SsXOsaIM62BYHoM38Gay4748`

```text
// SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
// SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
// SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
package com.sconnect.server.service.security.auth.jwt;

import org.springframework.security.authentication.CredentialsExpiredException;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.AuthenticationException;
import org.springframework.stereotype.Component;
import org.springframework.util.Assert;
import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.dao.customer.CustomerService;
import com.sconnect.server.service.security.auth.AbstractAuthenticationProvider;
import com.sconnect.server.service.security.auth.RefreshAuthenticationToken;
import com.sconnect.server.service.security.auth.TokenOutdatingService;
import com.sconnect.server.service.security.model.SecurityUser;
import com.sconnect.server.service.security.model.UserPrincipal;
import com.sconnect.server.service.security.model.token.JwtTokenFactory;
import com.sconnect.server.service.security.model.token.RawAccessJwtToken;
import com.sconnect.server.service.security.permission.UserPermissionsService;
import com.sconnect.server.service.user.cache.UserAuthDetailsCache;

@Component
public class RefreshTokenAuthenticationProvider extends AbstractAuthenticationProvider {

    private final JwtTokenFactory tokenFactory;
    private final TokenOutdatingService tokenOutdatingService;

    public RefreshTokenAuthenticationProvider(JwtTokenFactory jwtTokenFactory, UserAuthDetailsCache userAuthDetailsCache,
                                              UserPermissionsService userPermissionsService, CustomerService customerService,
                                              TokenOutdatingService tokenOutdatingService) {
        super(customerService, userAuthDetailsCache, userPermissionsService);
        this.tokenFactory = jwtTokenFactory;
        this.tokenOutdatingService = tokenOutdatingService;
    }

    @Override
    public Authentication authenticate(Authentication authentication) throws AuthenticationException {
        Assert.notNull(authentication, "No authentication data provided");
        RawAccessJwtToken rawAccessToken = (RawAccessJwtToken) authentication.getCredentials();
        SecurityUser unsafeUser = tokenFactory.parseRefreshToken(rawAccessToken.token());
        UserPrincipal principal = unsafeUser.getUserPrincipal();

        SecurityUser securityUser;
        if (principal.getType() == UserPrincipal.Type.USER_NAME) {
            securityUser = authenticateByUserId(TenantId.SYS_TENANT_ID, unsafeUser.getId(), null, false);
        } else {
            securityUser = authenticateByPublicId(principal.getValue());
        }
        securityUser.setSessionId(unsafeUser.getSessionId());
        if (tokenOutdatingService.isOutdated(rawAccessToken.token(), securityUser.getId())) {
            throw new CredentialsExpiredException("Token is outdated");
        }

        return new RefreshAuthenticationToken(securityUser);
    }

    private SecurityUser authenticateByPublicId(String publicId) {
        return super.authenticateByPublicId(publicId, "Refresh token", null);
    }

    @Override
    public boolean supports(Class<?> authentication) {
        return (RefreshAuthenticationToken.class.isAssignableFrom(authentication));
    }

}
```

## 工具调用 · `bash`

调用 ID：`call_00_LRVva9IrsRkoWETuoCWZ0053`

```text
{
  "description": "Check changeOwner endpoint exposure",
  "command": "cd app/deliverable/core/src; grep -rn \"changeOwner\" --include=*.java application/src/main/java | head; echo ---; grep -n \"changeOwner\" -B 8 -A 12 application/src/main/java/com/sconnect/server/controller/UserController.java 2>/dev/null | head -40"
}
```

### 实际结果 · `bash` · `call_00_LRVva9IrsRkoWETuoCWZ0053`

```text
application/src/main/java/com/sconnect/server/controller/OwnerController.java:74:    @ApiOperation(value = "Change owner to tenant (changeOwnerToTenant)",
application/src/main/java/com/sconnect/server/controller/OwnerController.java:79:    public void changeOwnerToTenant(@Parameter(description = TENANT_ID_PARAM_DESCRIPTION)
application/src/main/java/com/sconnect/server/controller/OwnerController.java:97:        changeOwner(getCurrentUser().getTenantId(), targetOwnerId, entityId);
application/src/main/java/com/sconnect/server/controller/OwnerController.java:103:    @ApiOperation(value = "Change owner to customer (changeOwnerToCustomer)",
application/src/main/java/com/sconnect/server/controller/OwnerController.java:109:    public void changeOwnerToCustomer(@Parameter(description = CUSTOMER_ID_PARAM_DESCRIPTION)
application/src/main/java/com/sconnect/server/controller/OwnerController.java:136:        changeOwner(currentUser.getTenantId(), targetOwnerId, entityId);
application/src/main/java/com/sconnect/server/controller/OwnerController.java:142:    private EntityId changeOwner(TenantId tenantId, EntityId targetOwnerId, EntityId entityId) throws SconnectException {
application/src/main/java/com/sconnect/server/service/security/permission/DefaultOwnersCacheService.java:158:            userService.changeOwner(targetUser, targetOwnerId);
application/src/main/java/com/sconnect/server/service/edge/rpc/processor/entityview/BaseEntityViewProcessor.java:43:            changeOwnerIfRequired(tenantId, entityViewById.getCustomerId(), entityViewId);
application/src/main/java/com/sconnect/server/service/edge/rpc/processor/BaseEdgeProcessor.java:468:    protected void changeOwnerIfRequired(TenantId tenantId, CustomerId customerId, EntityId entityId) throws SconnectException {
---
```

## 工具调用 · `bash`

调用 ID：`call_00_YuTbgqCeqC22cJ70vNw47050`

```text
{
  "description": "Check UserController constructor fields",
  "command": "cd app/deliverable/core/src; sed -n '96,132p' application/src/main/java/com/sconnect/server/controller/UserController.java; echo ---; grep -n \"RequiredArgsConstructor\\|private final\\|@Autowired\" application/src/main/java/com/sconnect/server/controller/UserController.java | head -20"
}
```

### 实际结果 · `bash` · `call_00_YuTbgqCeqC22cJ70vNw47050`

```text
import static com.sconnect.server.controller.ControllerConstants.PAGE_SIZE_DESCRIPTION;
import static com.sconnect.server.controller.ControllerConstants.RBAC_DELETE_CHECK;
import static com.sconnect.server.controller.ControllerConstants.RBAC_GROUP_READ_CHECK;
import static com.sconnect.server.controller.ControllerConstants.RBAC_READ_CHECK;
import static com.sconnect.server.controller.ControllerConstants.RBAC_WRITE_CHECK;
import static com.sconnect.server.controller.ControllerConstants.SORT_ORDER_DESCRIPTION;
import static com.sconnect.server.controller.ControllerConstants.SORT_PROPERTY_DESCRIPTION;
import static com.sconnect.server.controller.ControllerConstants.SYSTEM_AUTHORITY_PARAGRAPH;
import static com.sconnect.server.controller.ControllerConstants.SYSTEM_OR_TENANT_OR_CUSTOMER_AUTHORITY_PARAGRAPH;
import static com.sconnect.server.controller.ControllerConstants.TENANT_ID;
import static com.sconnect.server.controller.ControllerConstants.TENANT_ID_PARAM_DESCRIPTION;
import static com.sconnect.server.controller.ControllerConstants.TENANT_OR_CUSTOMER_AUTHORITY_PARAGRAPH;
import static com.sconnect.server.controller.ControllerConstants.USER_ID_PARAM_DESCRIPTION;
import static com.sconnect.server.controller.ControllerConstants.USER_TEXT_SEARCH_DESCRIPTION;
import static com.sconnect.server.controller.ControllerConstants.UUID_WIKI_LINK;
import static com.sconnect.server.dao.entity.BaseEntityService.NULL_CUSTOMER_ID;

@RequiredArgsConstructor
@RestController
@ScCoreComponent
@RequestMapping("/api")
public class UserController extends BaseController {

    public static final String USER_ID = "userId";
    public static final String PATHS = "paths";
    public static final String YOU_DON_T_HAVE_PERMISSION_TO_PERFORM_THIS_OPERATION = "You don't have permission to perform this operation!";
    public static final String MOBILE_TOKEN_HEADER = "X-Mobile-Token";

    @Value("${security.user_token_access_enabled}")
    private boolean userTokenAccessEnabled;

    private final MailService mailService;
    private final UserPermissionsService userPermissionsService;
    private final JwtTokenFactory tokenFactory;
    private final ApplicationEventPublisher eventPublisher;
    private final ScUserService scUserService;
    private final EntityQueryService entityQueryService;
---
13:import lombok.RequiredArgsConstructor;
113:@RequiredArgsConstructor
127:    private final MailService mailService;
128:    private final UserPermissionsService userPermissionsService;
129:    private final JwtTokenFactory tokenFactory;
130:    private final ApplicationEventPublisher eventPublisher;
131:    private final ScUserService scUserService;
132:    private final EntityQueryService entityQueryService;
133:    private final EntityService entityService;
```

## 工具调用 · `bash`

调用 ID：`call_01_Z3uzvrZPAzKMKVt2E5Ud6014`

```text
{
  "description": "Check test evidence summary",
  "command": "cd \"/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab\"; sed -n '1,60p' records/sprint-1/B1/20261214-completion/README.md 2>/dev/null | head -60"
}
```

### 实际结果 · `bash` · `call_01_Z3uzvrZPAzKMKVt2E5Ud6014`

````text
# Sprint 1 后端补齐与真实链路验收

执行日期：2026-12-15（继续 12 月 14 日的本地工作）。

基线提交为 `946f90e`（`feat/8-simulation-client`，包含已提交的草稿 PR #10）。本目录中的实现、测试、文档和记录均为本次本地改动，未提交、未推送。关联任务为 [#8](https://github.com/k0mondor/SE-Testing-Lab/issues/8)。

## 本次结论

本地候选实现覆盖 Sprint 1 的固定算例、工程师角色、真实登录和服务端拒绝、参数检查、S1 真实调用、异常映射及恢复回归。权限矩阵和错误响应封装仍需 G0 确认，DSH 四角色真实会话仍缺，不能把本次记录写成整个 Issue #8 已验收。

| 验收项 | 结果 | 证据 |
|---|---|---|
| 工程师角色进入枚举、用户校验、激活、密码登录及 JWT | 通过；四角色 JWT 往返及五类真实账号登录均完成 | `application-tests.txt`、`provision.txt`、`http-live.txt` |
| 只有工程师可运行固定算例 | 通过；系统管理员、两个租户管理员、普通客户均被 403 拒绝，未登录/坏令牌/篡改令牌为 401 | `http-live.txt` |
| 角色分配和租户边界 | 通过；本租户管理员可创建、激活工程师；普通客户、系统管理员及其他租户管理员均不能分配 | `provision.txt`、`http-live.txt` |
| 伪造用户/租户字段及非法参数 | 通过；额外字段、伪造租户、未知算例、错误类型、数组、null、空体、坏 JSON 和非 JSON 类型均拒绝 | `controller-green.txt`、`http-live.txt` |
| core 调真实 S1 的数值 | 通过；空对象与显式固定算例均返回两节点、一线路；与同学 1 解析参考的电压/负载率绝对误差在约定容差内 | `http-live.txt`、上一轮 `s1-reference.json` |
| 不收敛、坏结果、服务错误、超时与脱敏 | 通过；真实 HTTP 链分别得到 422、502 或 504，响应不含内部地址、凭证或下游正文 | `http-downstream.txt` |
| 故障恢复 | 通过；恢复真实 S1 后无需重启 core，工程师再次运行得到 HTTP 200 和完整结果 | `http-recovery.txt` |
| 可启动 core 构建与模块回归 | 通过；application 模块四项测试共 12 项通过，boot jar 构建成功 | `application-tests.txt`、`core-application.txt` |
| DSH 四角色真实任务及可见会话导出 | 未完成；运行环境没有已配置的老师授权模型或真实会话，未补造记录 | 本说明及上一轮 `dsh-preflight.txt` |

## 实现范围

- `Authority` 新增 `SIMULATION_ENGINEER`；前端角色枚举和会话 scope 白名单接受该令牌。
- 用户校验要求工程师属于请求租户、无客户；控制器只允许本租户管理员分配该角色；JWT 继续按已有工厂签发和验签。
- `/api/simulation/run` 从安全上下文检查工程师和有效租户，只接受空对象或唯一固定算例，只向内部 S1 发送规范 JSON，只投影公开结果。
- 内部客户端使用连接超时和完整请求超时，区分 422 未收敛、非 200/422、超时、线程中断、坏 JSON 和无效指标；对外只返回固定错误码。
- 默认请求超时与 S1 临时契约对齐为 5 秒。连接默认 2 秒。没有新增表或迁移，角色保存在原 `authority` 字段。
- 说明见 [Sprint 1 后端接口与账号说明](../../../../docs/backend-sprint1.md)。

## 模块测试与构建

环境为 macOS arm64、Temurin JDK 25.0.2、Maven 3.9.14；隔离实例另用 PostgreSQL 16.16、CPython 3.13.2、pandapower 3.5.6 和同学 1 的真实 Waitress 入口。未使用 Docker 作为本次真实登录运行环境。

1. 新增空请求体测试后，先运行隔离控制器套件。`controller-red.txt` 记录 5 项中 1 项因 `JsonNode.size()` 空指针报错，退出码 1；这是有效功能红灯。修复先校验对象后，`controller-green.txt` 记录 6 项全部通过，含 422、503 脱敏和 504 超时。
2. 按仓库部署脚本生成 `dao:tests` 附属包，并在完整 application 模块中运行：

   ```sh
   mvn -B -ntp -f app/deliverable/core/src/application/pom.xml \
     -Dtest=SimulationControllerTest,SimulationJwtTest,UserRoleAssignmentTest,SimulationEngineerValidatorTest \
     -Dsurefire.failIfNoSpecifiedTests=false test
   ```

   `application-tests.txt` 记录 12 项通过、0 失败、0 错误、0 跳过，退出码 0：角色校验 3 项、角色分配拒绝 2 项、JWT 1 项、控制器 6 项。
3. 实际打包使用 `core-application.txt` 的 Maven 命令，生成 `application/target/sconnect-4.4.1-SNAPSHOT-boot.jar`。`core-application.exit` 为 0。首次 `core-package.txt` 失败于跳过测试编译后缺少 `dao:tests`，不是 Java 编译失败；按部署流程补齐后成功。构建默认不跑业务测试，因此构建成功与本目录的 12 项模块测试分开报告。

## 真实账号与真实 S1

执行方式见 `provision_live.py`、`verify_sprint1.py`、`downstream_stub.py`、`verify_downstream.py`。脚本只打印步骤和状态，不打印账号、密码、令牌或响应敏感内容。临时凭据文件权限设为 `0600`，验收结束已删除。

1. 在空 PostgreSQL 用仓库安装器创建 schema 与系统数据。首次安装因仓库已知的 `dashboards.json` 无效 Base64 失败；只对构建暂存目录运行 `deploy/repair-widget-images.mjs` 后，在新空库安装成功。原始应用资料未修改。见 `install-attempt-image-failure.txt`、`install-data-repair.json`、`install-fresh-db-final.txt`。
2. 启动隔离 core。第一次直接启动未传安装资源目录，创建租户时返回 500；显式传入已修复的构建数据目录后，同一代码创建租户、用户和激活链接成功。这一部署注意项已写入接口说明。最终服务启动记录见 `core-start-final.txt`。
3. `provision.txt` 记录随机生成并激活系统管理员、两个租户的管理员、普通客户和仿真工程师；五类账号均真实登录，令牌 profile 中的 authority 正确。
4. `http-live.txt` 共 56 条通过：普通/系统/租户管理员运行拒绝，跨租户角色分配拒绝，坏密码和令牌拒绝，非法输入拒绝，工程师两次真实运行及数值参考通过。
5. 停掉真实 S1 后，在同一端口启动本目录故障桩。`http-downstream.txt` 共 6 条通过：S1 422 和结果 `converged=false` 均映射 422；坏结果映射 502；含内部地址/伪凭证的 503 映射为不含敏感信息的 502；慢响应 5.01 秒得到 504。恢复真实 S1 后，`http-recovery.txt` 记录无需重启 core 即再次成功。

真实运行只监听回环端口。验收后 core、S1、桩进程和隔离 PostgreSQL 已正常停止，数据目录保留；没有清空既有数据库或容器卷。

## 保留的失败与缺失
````

## 工具调用 · `bash`

调用 ID：`call_00_bof8nqVoKdNWeV4zOmyu2797`

```text
{
  "description": "Check DB mapping of authority enum",
  "command": "cd app/deliverable/core/src; grep -n \"authority\" -B 3 -A 3 dao/src/main/java/com/sconnect/server/dao/model/sql/UserEntity.java | head -20; echo ---; grep -rn \"authority\" --include=*.sql dao/src/main/resources 2>/dev/null | head -5"
}
```

### 实际结果 · `bash` · `call_00_bof8nqVoKdNWeV4zOmyu2797`

```text
---
dao/src/main/resources/sql/schema-entities.sql:531:    authority varchar(255),
```

## 工具调用 · `bash`

调用 ID：`call_01_LrWEPpOA8MYghPC8zEf88481`

```text
{
  "description": "Check enum storage and code consumers",
  "command": "cd app/deliverable/core/src; grep -rn \"EnumType\\|@Enumerated\" --include=*.java dao/src/main/java/com/sconnect/server/dao/model/sql/UserEntity.java dao/src/main/java/com/sconnect/server/dao/model/sql/ 2>/dev/null | head -5; echo ---; grep -rn \"Authority.values()\\|getCode()\" --include=*.java application/src/main/java dao/src/main/java common/data/src/main/java | grep -i \"authority\" | head -10"
}
```

### 实际结果 · `bash` · `call_01_LrWEPpOA8MYghPC8zEf88481`

```text
dao/src/main/java/com/sconnect/server/dao/model/sql/DeviceProfileEntity.java:10:import jakarta.persistence.EnumType;
dao/src/main/java/com/sconnect/server/dao/model/sql/DeviceProfileEntity.java:48:    @Enumerated(EnumType.STRING)
dao/src/main/java/com/sconnect/server/dao/model/sql/DeviceProfileEntity.java:55:    @Enumerated(EnumType.STRING)
dao/src/main/java/com/sconnect/server/dao/model/sql/DeviceProfileEntity.java:59:    @Enumerated(EnumType.STRING)
dao/src/main/java/com/sconnect/server/dao/model/sql/DeviceGroupOtaPackageEntity.java:7:import jakarta.persistence.EnumType;
---
common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java:22:    public int getCode() {
common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java:29:            for (Authority current : Authority.values()) {
```

## 工具调用 · `bash`

调用 ID：`call_00_Dysu5mHykjzXJkrAiX741576`

```text
{
  "description": "Inspect UserEntity authority mapping",
  "command": "cd app/deliverable/core/src; sed -n '1,120p' dao/src/main/java/com/sconnect/server/dao/model/sql/UserEntity.java | grep -n \"authority\\|Authority\\|Convert\\|Enumerated\\|Column\" "
}
```

### 实际结果 · `bash` · `call_00_Dysu5mHykjzXJkrAiX741576`

```text
(no output)
[exit code: 1]
```

## 工具调用 · `bash`

调用 ID：`call_00_ET_SIiIUpbXdaBbTCGEx4qs5663`

```text
{
  "description": "Read UserEntity fields",
  "command": "cd app/deliverable/core/src; grep -rn \"authority\" dao/src/main/java/com/sconnect/server/dao/model/sql/UserEntity.java | head; echo ---; sed -n '1,80p' dao/src/main/java/com/sconnect/server/dao/model/sql/UserEntity.java"
}
```

### 实际结果 · `bash` · `call_00_ET_SIiIUpbXdaBbTCGEx4qs5663`

```text
---
// SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
// SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
// SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
package com.sconnect.server.dao.model.sql;

import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import lombok.Data;
import lombok.EqualsAndHashCode;
import com.sconnect.server.common.data.User;
import com.sconnect.server.dao.model.ModelConstants;

@Data
@EqualsAndHashCode(callSuper = true)
@Entity
@Table(name = ModelConstants.USER_PG_HIBERNATE_TABLE_NAME)
public final class UserEntity extends AbstractUserEntity<User> {

    public UserEntity() {
        super();
    }

    public UserEntity(User user) {
        super(user);
    }

    @Override
    public User toData() {
        return super.toUser();
    }

}
```

## 工具调用 · `bash`

调用 ID：`call_00_ET_onyF1IavsaHfR2Siaewz3907`

```text
{
  "description": "Check base user entity authority column",
  "command": "cd app/deliverable/core/src; grep -n \"authority\\|Authority\\|Enumerated\" -B 2 -A 2 dao/src/main/java/com/sconnect/server/dao/model/sql/AbstractUserEntity.java | head -20"
}
```

### 实际结果 · `bash` · `call_00_ET_onyF1IavsaHfR2Siaewz3907`

```text
8-import jakarta.persistence.Convert;
9-import jakarta.persistence.EnumType;
10:import jakarta.persistence.Enumerated;
11-import jakarta.persistence.MappedSuperclass;
12-import lombok.Data;
--
17-import com.sconnect.server.common.data.id.TenantId;
18-import com.sconnect.server.common.data.id.UserId;
19:import com.sconnect.server.common.data.security.Authority;
20-import com.sconnect.server.dao.model.BaseVersionedEntity;
21-import com.sconnect.server.dao.model.ModelConstants;
--
43-    private UUID customerId;
44-
45:    @Enumerated(EnumType.STRING)
46-    @Column(name = ModelConstants.USER_AUTHORITY_PROPERTY)
47:    private Authority authority;
48-
49-    @Column(name = ModelConstants.USER_EMAIL_PROPERTY, unique = true)
--
```

## 工具调用 · `bash`

调用 ID：`call_00_zxE5U3MDUTVPGc2LK9EY0385`

```text
{
  "description": "Check All user group permissions",
  "command": "cd app/deliverable/core/src; grep -rn \"findOrCreateTenantUsersGroup\\|findOrCreateUserGroupPermission(tenantId\" --include=*.java dao/src/main/java | head -20; echo ---; sed -n '480,510p' dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java"
}
```

### 实际结果 · `bash` · `call_00_zxE5U3MDUTVPGc2LK9EY0385`

```text
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:249:        findOrCreateTenantUsersGroup(tenantId);
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:319:    public EntityGroup findOrCreateTenantUsersGroup(TenantId tenantId) {
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:330:            findOrCreateUserGroupPermission(tenantId, tenantUsers.getId(), tenantUserRole.getId());
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:351:            findOrCreateUserGroupPermission(tenantId, tenantAdmins.getId(), tenantAdminRole.getId());
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:372:            findOrCreateUserGroupPermission(tenantId, customerUsers.getId(), customerUserRole.getId());
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:393:            findOrCreateUserGroupPermission(tenantId, customerAdmins.getId(), customerAdminRole.getId());
dao/src/main/java/com/sconnect/server/dao/group/BaseEntityGroupService.java:411:            findOrCreateUserGroupPermission(tenantId, publicUsers.getId(), publicUserRole.getId());
dao/src/main/java/com/sconnect/server/dao/edge/EdgeServiceImpl.java:439:        EntityGroup users = entityGroupService.findOrCreateTenantUsersGroup(tenantId);
---
    @Override
    public ListenableFuture<Optional<EntityGroup>> findPublicUserGroupAsync(TenantId tenantId, CustomerId publicCustomerId) {
        log.trace("Executing findPublicUserGroupAsync, tenantId [{}], publicCustomerId [{}]", tenantId, publicCustomerId);
        Validator.validateId(tenantId, id -> INCORRECT_TENANT_ID + id);
        Validator.validateId(publicCustomerId, id -> INCORRECT_CUSTOMER_ID + id);
        return findEntityGroupByTypeAndNameAsync(tenantId, publicCustomerId, EntityType.USER, EntityGroup.GROUP_PUBLIC_USERS_NAME);
    }

    private GroupPermission findOrCreateUserGroupPermission(TenantId tenantId, EntityGroupId userGroupId, RoleId roleId) {
        List<GroupPermission> userGroupPermissions =
                groupPermissionService.findGroupPermissionByTenantIdAndUserGroupIdAndRoleId(tenantId,
                        userGroupId, roleId, new PageLink(Integer.MAX_VALUE)).getData();
        if (userGroupPermissions.isEmpty()) {
            GroupPermission userGroupPermission = new GroupPermission();
            userGroupPermission.setTenantId(tenantId);
            userGroupPermission.setUserGroupId(userGroupId);
            userGroupPermission.setRoleId(roleId);
            return groupPermissionService.saveGroupPermission(tenantId, userGroupPermission);
        } else {
            return userGroupPermissions.get(0);
        }
    }

    private GroupPermission findOrCreateEntityGroupPermission(TenantId tenantId, EntityGroupId entityGroupId,
                                                              EntityType entityGroupType,
                                                              EntityGroupId userGroupId, RoleId roleId, boolean isPublic) {
        List<GroupPermission> entityGroupPermissions =
                groupPermissionService.findGroupPermissionByTenantIdAndEntityGroupIdAndUserGroupIdAndRoleId(tenantId,
                        entityGroupId, userGroupId, roleId, new PageLink(Integer.MAX_VALUE)).getData();
        if (entityGroupPermissions.isEmpty()) {
            GroupPermission entityGroupPermission = new GroupPermission();
```

## 工具调用 · `bash`

调用 ID：`call_00_lvhc35oUxXN3oLpDOiO49857`

```text
{
  "description": "Skim recorded acceptance evidence",
  "command": "cd \"/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab\"; head -30 records/sprint-1/B1/20261214-completion/provision.txt; echo ...; grep -n \"403\\|401\\|422\\|SYS_ADMIN\\|engineer\\|ENGINEER\" records/sprint-1/B1/20261214-completion/http-live.txt | head -30"
}
```

### 实际结果 · `bash` · `call_00_lvhc35oUxXN3oLpDOiO49857`

```text
PASS resume local sys_admin session from private file
PASS provision and login tenant-admin as TENANT_ADMIN
PASS provision and login other-tenant-admin as TENANT_ADMIN
PASS provision and login customer-user as CUSTOMER_USER
PASS provision and login simulation-engineer as SIMULATION_ENGINEER
PASS account fixture saved to private local file
...
17:PASS engineer fixture authority
18:PASS engineer login
19:PASS engineer profile
20:PASS engineer token identity
33:PASS engineer cannot assign roles
34:PASS customer engineer assignment denied
36:PASS sys_admin engineer assignment denied
38:PASS other_tenant_admin engineer assignment denied
```

## 工具调用 · `bash`

调用 ID：`call_00_1uDDWzqHRE2u6BwKNJrq9422`

```text
{
  "description": "Read recorded HTTP checks around role cases",
  "command": "cd \"/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab\"; sed -n '25,60p' records/sprint-1/B1/20261214-completion/http-live.txt"
}
```

### 实际结果 · `bash` · `call_00_1uDDWzqHRE2u6BwKNJrq9422`

```text
PASS tenant_admin run denied
PASS tenant_admin denial code
PASS other_tenant_admin run denied
PASS other_tenant_admin denial code
PASS customer run denied
PASS customer denial code
PASS sys_admin run denied
PASS sys_admin denial code
PASS engineer cannot assign roles
PASS customer engineer assignment denied
PASS customer assignment code
PASS sys_admin engineer assignment denied
PASS sys_admin assignment code
PASS other_tenant_admin engineer assignment denied
PASS other_tenant_admin assignment code
PASS unknown request field
PASS forged tenant field
PASS unknown case
PASS wrong field type
PASS array request
PASS null request
PASS missing request body
PASS malformed JSON
PASS non-JSON content type
PASS empty object
PASS empty object case
PASS empty object convergence
PASS empty object numeric reference
PASS explicit fixed case
PASS explicit fixed case case
PASS explicit fixed case convergence
PASS explicit fixed case numeric reference
SUMMARY HTTP role, rejection, input and numeric checks passed
```

## 工具调用 · `bash`

调用 ID：`call_00_MOumPI6SEM9Q31IAM37p2502`

```text
{
  "description": "Check login audit role handling",
  "command": "cd app/deliverable/core/src; grep -rn \"logLoginAction\" -A 30 application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java 2>/dev/null | head -45"
}
```

### 实际结果 · `bash` · `call_00_MOumPI6SEM9Q31IAM37p2502`

```text
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java:272:    public void logLoginAction(User user, Object authenticationDetails, ActionType actionType, Exception e) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java:273:        logLoginAction(user, authenticationDetails, actionType, null, e);
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-274-    }
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-275-
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-276-    @Override
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java:277:    public void logLoginAction(User user, Object authenticationDetails, ActionType actionType, String provider, Exception e) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-278-        String clientAddress = "Unknown";
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-279-        String browser = "Unknown";
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-280-        String os = "Unknown";
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-281-        String device = "Unknown";
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-282-        if (authenticationDetails instanceof RestAuthenticationDetails) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-283-            RestAuthenticationDetails details = (RestAuthenticationDetails) authenticationDetails;
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-284-            clientAddress = details.getClientAddress();
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-285-            if (details.getUserAgent() != null) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-286-                Client userAgent = details.getUserAgent();
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-287-                if (userAgent.userAgent != null) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-288-                    browser = userAgent.userAgent.family;
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-289-                    if (userAgent.userAgent.major != null) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-290-                        browser += " " + userAgent.userAgent.major;
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-291-                        if (userAgent.userAgent.minor != null) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-292-                            browser += "." + userAgent.userAgent.minor;
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-293-                            if (userAgent.userAgent.patch != null) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-294-                                browser += "." + userAgent.userAgent.patch;
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-295-                            }
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-296-                        }
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-297-                    }
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-298-                }
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-299-                if (userAgent.os != null) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-300-                    os = userAgent.os.family;
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-301-                    if (userAgent.os.major != null) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-302-                        os += " " + userAgent.os.major;
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-303-                        if (userAgent.os.minor != null) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-304-                            os += "." + userAgent.os.minor;
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-305-                            if (userAgent.os.patch != null) {
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-306-                                os += "." + userAgent.os.patch;
application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java-307-                                if (userAgent.os.patchMinor != null) {
```

## 工具调用 · `bash`

调用 ID：`call_00_8ITXiNH4EWivzSCsiNtx4998`

```text
{
  "description": "Check activation link endpoint authorization",
  "command": "cd app/deliverable/core/src; sed -n '306,318p' application/src/main/java/com/sconnect/server/controller/UserController.java; echo ---; grep -rn \"RoleType.GENERIC\\|TENANT_ADMIN\\|isTenantAdmin\" --include=*.java application/src/main/java/com/sconnect/server/service/security/permission/DefaultOwnersCacheService.java | head -10"
}
```

### 实际结果 · `bash` · `call_00_8ITXiNH4EWivzSCsiNtx4998`

```text
        } catch (Exception e) {
            throw new SconnectException("Couldn't send user activation email", SconnectErrorCode.GENERAL);
        }
    }

    @ApiOperation(value = "Get activation link (getActivationLink)",
            notes = "Get the activation link for the user. " +
                    "The base url for activation link is configurable in the general settings of system administrator. \n\n" + RBAC_READ_CHECK)
    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
    @GetMapping(value = "/user/{userId}/activationLink", produces = "text/plain")
    public String getActivationLink(@Parameter(description = USER_ID_PARAM_DESCRIPTION)
                                    @PathVariable(USER_ID) String strUserId,
                                    HttpServletRequest request) throws SconnectException {
---
application/src/main/java/com/sconnect/server/service/security/permission/DefaultOwnersCacheService.java:246:        if (Authority.TENANT_ADMIN.equals(securityUser.getAuthority()) &&
```

## 用户 / 父 Agent 输入

请立即收尾，不要继续扩展调查。基于已读材料只报告已确认的阻断/安全问题或明确未发现，并现在交付给项目经理。

## 助手可见结论

## 审计结论（B1-DSH-20261215，只读）

**1. 缺陷清单**
未发现阻断性缺陷或已确认的越权、漏校验问题。
- 分配：`UserController.java:222-227` 只允许本租户的 TENANT_ADMIN 分配该角色；`UserDataValidator.java:96-100` 要求该工程师属于请求租户且不绑定客户；`UserServiceImpl.java:225-226` 按调用方租户校验；`AuthController.java:76,87` 允许该工程师读取自身信息并注销；`authority.ts:9`、`auth.ts:73` 与后端角色保持一致。
- 运行：`SimulationController.java:39` 只允许持有有效租户的 SIMULATION_ENGINEER 访问；`:41-47,57-61,77-89` 拒绝伪造字段、数组、标量等非对象输入，并检查下游返回的字段与类型；`:63-74` 将超时、未收敛、服务异常和中断分别映射为约定错误；`SimulationClient.java:44-46` 区分 422 与其他失败。未发现将身份或请求中的字段传递给下游的路径。

**2. 非阻断问题/风险与未验证范围**
- `UserController.java:222-227` 的前置校验只以引擎角色构成拦截条件；更新既有工程师时，其角色不可变更这一点由校验器的既有逻辑保证，模块测试未覆盖这条更新路径。
- 模块测试未覆盖：TENANT_ADMIN 创建工程师的成功路径、`UserServiceImpl` 的实际调用链路、HTTP 层的 401/403 响应体结构；这些点依赖 `records/sprint-1/B1/20261214-completion/` 记录，未独立复验。
- 运行接口没有单独的响应字节上限（入站请求全局限制为 16 MiB），遇到超大请求时可能产生内存风险；重复的 JSON 键未被拒绝。
- webconsole 仅放行工程师会话；工程师登录后 `/api/system/params` 仍为 403（前端已忽略该错误），路由与菜单未接入，属于页面集成的后续工作。
- 真实环境的登录、跨租户和历史隔离未验证。

**3. 声明**
未修改任何文件，未运行测试。
