package com.sconnect.server.controller;

import com.fasterxml.jackson.annotation.JsonInclude;
import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.sconnect.server.common.data.page.PageData;
import com.sconnect.server.common.data.simulation.SimulationHistoryRecord;
import com.sconnect.server.common.data.simulation.SimulationRunStatus;
import com.sconnect.server.service.security.model.SecurityUser;
import com.sconnect.server.service.simulation.SimulationHistoryService;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/api/simulation/history")
public class SimulationHistoryController {
    private static final String ENGINEER_ACCESS =
            "hasAuthority('SIMULATION_ENGINEER') and principal.id != null and principal.tenantId != null and !principal.tenantId.isNullUid()";

    @JsonInclude(JsonInclude.Include.NON_NULL)
    public record HistoryItem(UUID runId, String caseId, Double loadFactor, JsonNode loads, String createdAt,
                              SimulationRunStatus status, String errorCode) {
    }

    @JsonInclude(JsonInclude.Include.NON_NULL)
    public record HistoryDetail(UUID runId, String caseId, Double loadFactor, JsonNode loads, String createdAt,
                                SimulationRunStatus status, String errorCode, JsonNode result) {
    }

    public record HistoryPage(List<HistoryItem> data, long totalElements, int totalPages, boolean hasNext) {
    }

    private final SimulationHistoryService historyService;
    private final ObjectMapper mapper;

    public SimulationHistoryController(SimulationHistoryService historyService, ObjectMapper mapper) {
        this.historyService = historyService;
        this.mapper = mapper;
    }

    @GetMapping
    @PreAuthorize(ENGINEER_ACCESS)
    public ResponseEntity<?> list(
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "20") int pageSize,
            @AuthenticationPrincipal SecurityUser user) {
        if (page < 0 || pageSize < 1 || pageSize > SimulationHistoryService.MAX_PAGE_SIZE) {
            return error(HttpStatus.BAD_REQUEST, "INVALID_INPUT", "输入参数错误");
        }
        PageData<SimulationHistoryRecord> records = historyService.findOwnedPage(
                user.getTenantId(), user.getId(), page, pageSize);
        try {
            List<HistoryItem> items = new ArrayList<>(records.getData().size());
            for (SimulationHistoryRecord record : records.getData()) {
                items.add(item(record));
            }
            return ResponseEntity.ok(new HistoryPage(items, records.getTotalElements(), records.getTotalPages(), records.hasNext()));
        } catch (JsonProcessingException e) {
            return error(HttpStatus.INTERNAL_SERVER_ERROR, "HISTORY_RESULT_INVALID", "历史结果无效");
        }
    }

    @GetMapping("/{runId}")
    @PreAuthorize(ENGINEER_ACCESS)
    public ResponseEntity<?> detail(@PathVariable String runId, @AuthenticationPrincipal SecurityUser user) {
        UUID id;
        try {
            id = UUID.fromString(runId);
            if (!id.toString().equalsIgnoreCase(runId)) {
                return error(HttpStatus.BAD_REQUEST, "INVALID_INPUT", "输入参数错误");
            }
        } catch (IllegalArgumentException e) {
            return error(HttpStatus.BAD_REQUEST, "INVALID_INPUT", "输入参数错误");
        }
        SimulationHistoryRecord record = historyService.findOwned(user.getTenantId(), user.getId(), id);
        if (record == null) {
            return error(HttpStatus.NOT_FOUND, "HISTORY_NOT_FOUND", "历史记录不存在");
        }
        try {
            JsonNode result = record.resultJson() == null ? null : mapper.readTree(record.resultJson());
            JsonNode loads = record.loadsJson() == null ? null : mapper.readTree(record.loadsJson());
            return ResponseEntity.ok(new HistoryDetail(record.runId(), record.caseId(), record.loadFactor(), loads,
                    time(record), record.status(), record.errorCode(), result));
        } catch (JsonProcessingException e) {
            return error(HttpStatus.INTERNAL_SERVER_ERROR, "HISTORY_RESULT_INVALID", "历史结果无效");
        }
    }

    private HistoryItem item(SimulationHistoryRecord record) throws JsonProcessingException {
        JsonNode loads = record.loadsJson() == null ? null : mapper.readTree(record.loadsJson());
        return new HistoryItem(record.runId(), record.caseId(), record.loadFactor(), loads,
                time(record), record.status(), record.errorCode());
    }

    private String time(SimulationHistoryRecord record) {
        return Instant.ofEpochMilli(record.createdAt()).toString();
    }

    private ResponseEntity<SimulationController.ErrorResponse> error(HttpStatus status, String code, String message) {
        return ResponseEntity.status(status).body(
                new SimulationController.ErrorResponse(new SimulationController.ErrorDetail(code, message)));
    }
}
