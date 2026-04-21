# Agentic Travel Recommendations API

AI-powered personalized travel recommendation service that provides endpoints for AI agents via the MCP protocol.

## Quick start

```bash
# Install dependencies
pip install -r config/requirements.txt

# Run demo
python scripts/cli.py demo

# Get recommendations
python scripts/cli.py recommend --member-id M001

# Get member profile
python scripts/cli.py profile --member-id M001

# Get partner rules
python scripts/cli.py rules --partner-id P001
```

## Project structure

```
mcpserver/
├── src/                           # Source code
│   ├── models.py                  # Data models
│   ├── mock_services.py           # Mock services
│   ├── rule_engine.py             # Rule engine 
│   ├── recommendation_service.py  # Recommendation service
│   └── mcp_server.py              # MCP Server
├── tests/                         # Unit tests
│   ├── test_models.py             # Model tests
│   ├── test_rule_engine.py        # Rule engine tests
│   ├── test_mock_services.py      # Mock service tests
│   └── test_recommendation_service.py  # Recommendation service tests
├── scripts/                       # Utility scripts
│   ├── cli.py                     # CLI demo
│   └── generate_doc.py            # Documentation generator
├── config/                        # Configuration files
│   ├── Dockerfile                 # Docker config
│   ├── docker-compose.yml         # Docker Compose config
│   └── requirements.txt           # Python dependencies
├── docs/                          # Documentation
│   ├── Challenge_Project.docx     # Original requirement document
│   ├── AGENTS.md                  # Project guidelines
│   └── *.docx                     # Other documents
├── main.py                        # MCP Server entry point
├── http_server.py                 # FastAPI HTTP service
└── README.md                      # Project documentation
```

---

## Testing guide

### Install test dependencies

```bash
pip install -r config/requirements.txt
```

### Run all tests

```bash
# Run all tests
pytest tests/ -v

# Run a single test file
pytest tests/test_rule_engine.py -v

# Run a specific test
pytest tests/test_rule_engine.py::TestRuleEngine::test_cruise_exclusion -v

# Generate coverage report
pytest tests/ -v --cov=src --cov-report=html
```

### Test Coverage

| Test File | Coverage |
|----------|----------|
| `test_models.py` | Data models, enums, serialization |
| `test_rule_engine.py` | Cruise exclusion, recommendation cap, combined rules |
| `test_mock_services.py` | Member data service, partner config service |
| `test_recommendation_service.py` | End-to-end recommendation flow, rule application |

### Expected Test Results

```
tests/test_models.py::TestLoyaltyTier PASSED
tests/test_models.py::TestBookingType PASSED
tests/test_models.py::TestTravelHistory PASSED
tests/test_models.py::TestMemberProfile PASSED
tests/test_models.py::TestPartnerRules PASSED
tests/test_rule_engine.py::TestRuleEngine::test_cruise_exclusion PASSED
tests/test_rule_engine.py::TestRuleEngine::test_recommendation_cap PASSED
tests/test_rule_engine.py::TestRuleEngine::test_combined_rules PASSED
tests/test_mock_services.py::TestMemberDataService PASSED
tests/test_mock_services.py::TestPartnerConfigService PASSED
tests/test_recommendation_service.py::TestRecommendationService PASSED
```

---

## Deployment Guide

### 方式一：Run Locally

```bash
# 1. Install dependencies
pip install -r config/requirements.txt

# 2. Run MCP Server (stdio mode)
python main.py

# 3. Or run HTTP API service
python http_server.py
# Access http://localhost:8000
# API docs http://localhost:8000/docs
```

### 方式二：Docker Deployment

```bash
# 1. Build Docker image
docker build -t arrivia-recommendations -f config/Dockerfile .

# 2. Run MCP Server container
docker run -it arrivia-recommendations

# 3. Run HTTP API service
docker run -p 8000:8000 arrivia-recommendations python -m uvicorn http_server:app --host 0.0.0.0 --port 8000
```

### 方式三：Docker Compose

```bash
# Enter config directory
cd config

# Start HTTP API service
docker-compose up api-server

# Run in background
docker-compose up -d api-server

# View logs
docker-compose logs -f api-server

# Run CLI demo
docker-compose run --rm cli-demo

# Stop services
docker-compose down
```

### 方式四：生产部署 (AWS/Azure)

#### AWS ECS 部署

```bash
# 1. 构建 Docker 镜像
docker build -t arrivia-recommendations -f config/Dockerfile .

# 2. 推送到 ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account>.dkr.ecr.us-east-1.amazonaws.com
docker tag arrivia-recommendations:latest <account>.dkr.ecr.us-east-1.amazonaws.com/arrivia-recommendations:latest
docker push <account>.dkr.ecr.us-east-1.amazonaws.com/arrivia-recommendations:latest

# 3. 使用 ECS Task Definition 部署
aws ecs update-service --cluster arrivia-cluster --service recommendations-service --force-new-deployment
```

#### Azure Container Instances 部署

```bash
# 1. 推送到 ACR
az acr login --name arriviaRegistry
docker tag arrivia-recommendations arriviaregistry.azurecr.io/recommendations:latest
docker push arriviaregistry.azurecr.io/recommendations:latest

# 2. 创建容器实例
az container create \
  --resource-group arrivia-rg \
  --name recommendations-api \
  --image arriviaregistry.azurecr.io/recommendations:latest \
  --cpu 1 --memory 1 \
  --ports 8000 \
  --dns-name-label arrivia-recommendations
```

---

## API 端点

### MCP 工具 (stdio 模式)

| 工具 | 描述 | 参数 |
|------|------|------|
| `get_recommendations` | 获取个性化旅行推荐 | `member_id` |
| `get_member_profile` | 获取成员档案 | `member_id` |
| `get_partner_rules` | 获取合作伙伴规则 | `partner_id` |

### HTTP API (FastAPI)

| 端点 | 方法 | 描述 |
|------|------|------|
| `/` | GET | 服务信息 |
| `/health` | GET | 健康检查 |
| `/recommendations/{member_id}` | GET | 获取推荐 |
| `/members/{member_id}` | GET | 获取成员档案 |
| `/partners/{partner_id}` | GET | 获取合作伙伴规则 |

---

## 环境变量

| 变量名 | 默认值 | 描述 |
|--------|--------|------|
| `LOG_LEVEL` | INFO | 日志级别 |
| `PORT` | 8000 | HTTP 服务端口 |

---

## Mock 数据

**成员数据**：
- M001: Platinum 等级，Partner P001（排除游轮，限制3条）
- M002: Gold 等级，Partner P002（无限制）
- M003: Silver 等级，Partner P001（排除游轮，限制3条）

**合作伙伴规则**：
- P001: 最多 3 条推荐，排除 cruise
- P002: 无限制，无排除
- P003: 最多 5 条推荐，排除 car

---

## Section A — Architecture & Trade-offs

### Architecture Overview

The system uses a four-layer architecture:

1. **MCP Server Layer**：Exposes AI agent-discoverable tools（`get_recommendations`, `get_member_profile`, `get_partner_rules`）
2. **Recommendation Service Layer**：Coordinates member data retrieval, recommendation generation, and rule application
3. **Rule Engine Layer**：Executes partner-specific rules（ecommendation caps, category exclusions）
4. **Mock Service Layer**：Simulates member data service and partner configuration service

Data Flow: AI agent → MCP Server → Recommendation Service → Rule Engine → Mock Services

### 设计权衡

**权衡 1：Mock vs 真实服务集成**
- 选择：使用 Mock 服务而非集成真实 API
- 理由：项目目标是概念验证，评估的是服务设计而非集成能力。Mock 服务可以快速迭代，无需处理认证、网络、速率限制等复杂性。

**权衡 2：规则引擎位置**
- 选择：规则引擎在推荐生成后执行
- 理由：这样可以将推荐逻辑和规则逻辑解耦。替代方案是在生成时就过滤，但那样会让推荐逻辑与合作伙伴规则耦合，难以测试和维护。

### 处理合作伙伴配置变更

当合作伙伴突然修改规则（如新增类别排除或调整推荐上限）：

1. **无需代码变更**：规则从合作伙伴配置服务读取，配置变更自动生效
2. **无缓存策略**（当前实现）：每次请求实时读取配置，保证规则最新
3. **生产环境建议**：添加 5 分钟 TTL 缓存，平衡实时性和性能。配置服务变更时发送事件通知失效缓存。

---

## Section B — 生产就绪与事件响应

### 事件运行手册：游轮推荐违规

**问题描述**：成员报告 AI Concierge 显示游轮推荐，但合作伙伴配置排除游轮。

**诊断流程**：

1. **获取成员信息**
   ```bash
   python scripts/cli.py profile --member-id <member_id>
   ```
   确认成员关联的 `partner_id`

2. **检查合作伙伴规则**
   ```bash
   python scripts/cli.py rules --partner-id <partner_id>
   ```
   确认 `excluded_categories` 是否包含 `cruise`

3. **检查规则引擎日志**
   - 查找该请求的日志，确认 `applied_rules` 字段
   - 确认规则引擎是否正确执行了排除

4. **可能原因**：
   - 配置服务返回错误规则（配置服务问题）
   - 规则引擎未正确应用（代码 bug）
   - 缓存过期（如有缓存）

5. **快速修复**：
   - 如果是配置问题，修复配置服务
   - 如果是代码 bug，回滚或热修复
   - 临时禁用该合作伙伴的 AI Concierge 功能

### Part B2 — AI 编码助手错误场景

**场景**：AI 编码助手建议在推荐服务中硬编码规则：

```python
# AI 建议的错误实现
def get_recommendations(member_id):
    if member.partner_id == "P001":
        recommendations = [r for r in recs if r.type != "cruise"]
    # 其他合作伙伴的硬编码...
```

**为什么错误**：
1. 规则应该从配置服务读取，而非硬编码
2. 新增合作伙伴需要修改代码
3. 违反"合作伙伴配置只读"约束的精神

**如何发现**：
- 代码审查时检查是否有针对特定 partner_id 的条件分支
- 单元测试覆盖：确认规则来自配置服务而非硬编码

**执行前检查**：
1. 规则是否从 `PartnerConfigService.get_rules()` 获取？
2. 是否有针对特定 partner_id 的硬编码逻辑？
3. 新增合作伙伴是否需要修改代码？

---

## Section C — AI 使用日志

### 交互 1：MCP Server 结构设计
- **请求**：如何实现 MCP Server 端点
- **AI 给出**：使用 `mcp` Python SDK，定义 `list_tools` 和 `call_tool` 装饰器
- **保留**：整体结构正确，使用了标准 MCP 协议
- **修改**：调整了工具描述，更清晰说明参数和返回值

### 交互 2：规则引擎设计
- **请求**：如何实现合作伙伴规则执行
- **AI 给出**：在推荐生成时过滤
- **拒绝**：没有采纳，因为会让推荐逻辑与规则耦合
- **我的方案**：独立的规则引擎，在生成后执行，解耦推荐逻辑和规则逻辑

### 交互 3：数据模型设计
- **请求**：定义成员和推荐的数据结构
- **AI 给出**：使用 Pydantic 定义模型
- **保留**：Pydantic 提供类型验证和 JSON 序列化
- **修改**：添加了 `LoyaltyTier` 和 `BookingType` 枚举，避免字符串硬编码


完整测试列表

  测试 1：获取成员档案
   查询成员 M001 的档案

  测试 2：获取合作伙伴规则
   查询合作伙伴 P001 的规则

  测试 3：获取推荐（有限制）
   为成员 M001 获取旅行推荐

  测试 4：获取推荐（无限制）
   为成员 M002 获取旅行推荐

  测试 5：验证推荐上限
   

  测试 6：验证类别排除
   检查 M001 的推荐中是否有游轮，P001 排除游轮

  测试 7：验证无排除
   检查 M002 的推荐中是否有游轮，P002 无排除

  测试 8：错误处理
   查对比 M001 和 M002 的推荐数量，M001 限制 3 条，M002 无限制询不存在的成员 M999