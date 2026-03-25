# eVTOL 三余度飞控计算机表决系统工程 Agent 项目 v2.0

基于 CrewAI 的层次化流程，严格按照 ARP4754B V-Model + DO-178C/DO-254 + ARP4761A 全生命周期流程设计。

## 核心升级点

- 生成的**所有文档**均为**生产级、可直接导入开发流程**的格式
- **软件设计阶段**：输出**真实、可直接编译的 C 语言代码**（fcc_triple_voter.h + fcc_triple_voter.c + fcc_voter_test.c）
- **安全编码规范**：代码**100% 符合 MISRA C:2012（所有 Mandatory + Required 规则）+ DO-178C DAL A 安全编码要求**
- 新增专用 Tool：`SaveSafeCCodeTool`，自动将 C 代码保存到 `outputs/04_Design/software/` 目录

## 项目结构

```
evtol_fcc_system_engineering_crew_v2/
├── main.py              # 启动入口
├── crew.py              # Crew 编排
├── agents.py            # 8 个专业 Agent 定义
├── tasks.py             # 7 个阶段 Task 定义
├── tools.py             # 自定义工具（含 SaveSafeCCodeTool）
├── config.py            # 配置
├── requirements.txt     # 依赖
├── .env                 # API Key
└── outputs/             # 交付物目录
    └── 04_Design/software/  # C 代码输出目录
```

## 快速开始

1. 安装依赖：
```bash
pip install -r requirements.txt
```

2. 运行：
```bash
python main.py
```

## 7 大阶段

1. 规划与准备阶段 (Certification Plan)
2. 安全评估阶段 (FHA/PSSA/CMA/SSA)
3. 需求工程阶段 (HLR/LLR/Traceability)
4. 硬件设计阶段
5. **软件设计阶段（输出 MISRA C 合规代码）**
6. 验证计划阶段
7. 最终认证包阶段

## 输出文件

- **软件代码**：fcc_triple_voter.h, fcc_triple_voter.c, fcc_voter_test.c
- **所有文档**：Markdown 格式，可直接用 weasyprint 转 PDF