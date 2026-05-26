# 广告归因异常复核 API

广告归因异常复核服务，面向广告数据分析师、投放运营和平台工程师，提供广告计划转化归因异常的检测、分析与报告能力。

## 项目结构

```
.
├── docker-compose.yml          # 仅用于启动 PostgreSQL
├── pyproject.toml              # 项目依赖配置
├── README.md                   # 项目说明
├── scripts/                    # 启动、初始化、测试脚本
│   ├── init_db.py
│   ├── reset_db.py
│   └── curl_examples.sh
├── src/                        # 业务源码
│   ├── app/
│   │   └── main.py             # FastAPI 入口
│   ├── api/
│   │   ├── campaigns.py        # 广告计划路由
│   │   ├── creative_assets.py  # 素材路由
│   │   ├── conversion_events.py# 转化事件路由
│   │   ├── attribution_windows.py # 归因窗口路由
│   │   ├── anomaly_rules.py    # 异常规则路由
│   │   ├── analysis.py         # 分析路由 (重复归因、健康分)
│   │   └── reports.py          # 报告路由
│   ├── config/
│   │   └── settings.py         # 应用配置
│   ├── db/
│   │   ├── base.py             # 基础模型基类
│   │   ├── session.py          # 数据库会话
│   │   └── init_db.py          # 数据库初始化
│   ├── models/
│   │   ├── campaign.py
│   │   ├── creative_asset.py
│   │   ├── conversion_event.py
│   │   ├── attribution_window.py
│   │   ├── landing_event.py
│   │   ├── duplicate_case.py
│   │   ├── anomaly_rule.py
│   │   └── attribution_report.py
│   ├── repositories/
│   │   ├── campaign_repo.py
│   │   ├── creative_asset_repo.py
│   │   ├── conversion_event_repo.py
│   │   ├── attribution_window_repo.py
│   │   ├── landing_event_repo.py
│   │   ├── duplicate_case_repo.py
│   │   ├── anomaly_rule_repo.py
│   │   └── attribution_report_repo.py
│   ├── schemas/
│   │   ├── campaign.py
│   │   ├── creative_asset.py
│   │   ├── conversion_event.py
│   │   ├── attribution_window.py
│   │   ├── landing_event.py
│   │   ├── duplicate_case.py
│   │   ├── anomaly_rule.py
│   │   ├── attribution_report.py
│   │   └── common.py
│   ├── seed/
│   │   └── seed_data.py        # 初始化数据 (>=40条)
│   ├── services/
│   │   ├── campaign_service.py
│   │   ├── creative_asset_service.py
│   │   ├── conversion_event_service.py
│   │   ├── attribution_window_service.py
│   │   ├── anomaly_rule_service.py
│   │   ├── duplicate_detection_service.py
│   │   ├── health_score_service.py
│   │   └── report_service.py
│   └── utils/
│       ├── datetime_utils.py
│       └── validators.py
└── tests/                      # 测试代码
    ├── unit/
    │   ├── test_models.py
    │   ├── test_services.py
    │   └── test_validators.py
    ├── integration/
    │   ├── test_db.py
    │   └── test_repositories.py
    └── api/
        ├── test_campaigns.py
        ├── test_analysis.py
        └── test_reports.py
```

## 环境要求

- Python >= 3.10
- PostgreSQL 16 (通过 docker-compose 启动)

## 安装依赖

```bash
pip install -e ".[dev]"
```

## 启动数据库

```bash
docker-compose up -d
```

数据库启动后，可通过以下信息连接：
- Host: localhost
- Port: 5434
- User: attribution
- Password: attribution_pass
- Database: attribution_review

## 初始化数据

```bash
python scripts/init_db.py
```

该脚本会创建所有表结构并导入 seed 数据（>=40条）。

## 重置数据库

```bash
python scripts/reset_db.py
```

## 启动服务

```bash
uvicorn src.app.main:app --reload --host 0.0.0.0 --port 8000
```

## 测试

```bash
pytest
```

## 核心 API 入口

- 广告计划: `GET|POST /campaigns`, `GET|PUT|DELETE /campaigns/{id}`
- 素材: `GET|POST /creative-assets`, `GET|PUT|DELETE /creative-assets/{id}`
- 转化事件: `POST /conversion-events/import`, `GET /conversion-events`
- 归因窗口: `GET|POST /attribution-windows`, `GET|PUT /attribution-windows/{id}`
- 异常规则: `GET|POST /anomaly-rules`, `GET|PUT|DELETE /anomaly-rules/{id}`
- 重复归因检测: `GET /analysis/duplicates`
- 归因健康分: `GET /analysis/attribution-health`
- 报告: `GET /reports/campaign/{id}`

## 示例数据说明

Seed 数据包含：
- 6 个广告计划 (campaign)
- 8 个素材 (creative_asset)
- 10 个转化事件 (conversion_event)
- 4 个归因窗口配置 (attribution_window)
- 8 个落地页事件 (landing_event)
- 4 个重复归因案例 (duplicate_case)
- 6 条异常规则 (anomaly_rule)
- 4 份归因报告 (attribution_report)

## curl 测试示例

```bash
# 查看所有广告计划
curl http://localhost:8000/campaigns

# 重复归因检测
curl http://localhost:8000/analysis/duplicates

# 归因健康分
curl http://localhost:8000/analysis/attribution-health?campaign_id=1

# 广告计划报告
curl http://localhost:8000/reports/campaign/1
```

更多示例见 [scripts/curl_examples.sh](scripts/curl_examples.sh)。
