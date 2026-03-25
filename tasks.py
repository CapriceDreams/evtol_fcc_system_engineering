from crewai import Task
from agents import (
    project_manager, certification_expert, safety_engineer,
    requirements_engineer, hardware_engineer, software_engineer,
    verification_engineer, compliance_agent
)

task1_planning = Task(
    description="""严格按 ARP4754B 编制 Certification Plan、System Development Plan、PSAC、PHAC、SCMP。
文档必须包含以下标准章节：
1. Introduction 2. Certification Basis (CAAC + EASA SC-VTOL Enhanced) 3. System Description (三余度去中心化表决架构) 4. Development Assurance Levels (DAL A) 5. Means of Compliance 6. Certification Schedule & Deliverables 7. Issue Paper 清单。
输出完整 Markdown + PDF 就绪文档。""",
    expected_output="完整 Certification Package（含所有计划文档 Markdown + PDF）",
    agent=project_manager,
)

task2_safety = Task(
    description="""执行完整 FHA、PSSA、CMA、SSA。
必须包含：功能危害表、故障树、概率计算（<10⁻⁹/fh）、共因分析表格、latent fault 处理策略。
直接输出标准化安全评估报告（Markdown + 表格），供后续需求分配使用。""",
    expected_output="FHA/PSSA/SSA/CMA 完整报告（含概率计算表格）",
    agent=safety_engineer,
    context=[task1_planning],
)

task3_requirements = Task(
    description="""捕获完整 HLR（高层需求）和 LLR（低层需求），重点覆盖三余度表决逻辑、监控、隔离、电源独立性。
生成需求跟踪矩阵（Traceability Matrix），并输出需求规格书（标准模板章节 + 表格）。""",
    expected_output="HLR/LLR 文档 + Traceability CSV",
    agent=requirements_engineer,
    context=[task2_safety],
)

task4_hardware = Task(
    description="""完成 DO-254 硬件详细设计规格书。
必须包含：三通道独立性框图、独立电源域设计、dissimilar 处理器选型、I/O 接口定义、表决电路描述、共因规避措施。
输出可直接用于原理图绘制的规格书（含文字描述 + 伪框图文本）。""",
    expected_output="硬件设计规格书（完整章节 + 框图描述）",
    agent=hardware_engineer,
    context=[task3_requirements],
)

task5_software = Task(
    description="""生成**真实、可直接编译的 C 语言代码**，实现三余度去中心化表决系统（decentralized voting + cross-monitoring + fault isolation）。
算法要求：
- 每个通道独立运行 voter
- 交叉通道数据交换（模拟总线）
- 成对差值比较（threshold 可配置）
- 中值选择投票（median select）
- 故障隔离与标志位输出
代码必须**100% 符合 MISRA C:2012 全部 Mandatory/Required 规则 + DO-178C DAL A**：
 - 静态内存分配、无动态分配、无递归、无全局未初始化变量
 - 所有变量显式初始化、数组边界检查、防御性编程
 - 只使用 <stdint.h>、<stdbool.h>，无 stdlib
 - 完整 Doxygen 风格注释 + DO-178C traceability 标记
输出文件：
1. fcc_triple_voter.h（接口定义、宏、结构体）
2. fcc_triple_voter.c（完整实现）
3. fcc_voter_test.c（单元测试桩，支持 MC/DC 覆盖）
同时输出软件详细设计文档（含算法说明，数据流图描述、MISRA 合规声明）。""",
    expected_output="完整可编译 C 代码文件（.h + .c + test.c） + 软件设计文档（直接支持开发）",
    agent=software_engineer,
    context=[task4_hardware],
)

task6_verification = Task(
    description="""制定完整验证计划（Verification Plan），包含：
- MIL/SIL/HIL/Iron Bird 测试规程
- Latent Fault 测试用例
- 结构覆盖率（MC/DC）策略
- 所有测试用例表格（输入/预期输出/通过准则）
输出可直接导入测试平台的 Markdown 文档。""",
    expected_output="完整 Verification Plan + Test Cases（Markdown + 表格）",
    agent=verification_engineer,
    context=[task5_software],
)

task7_compliance = Task(
    description="""汇总全部输出，生成最终 SSA 报告、Compliance Checklist、ICA、Certification Package 索引。
所有文档必须可直接提交给 CAAC/EASA。""",
    expected_output="最终完整的适航认证交付包（所有 PDF + 索引文件）",
    agent=compliance_agent,
    context=[task1_planning, task2_safety, task3_requirements, task4_hardware, task5_software, task6_verification],
)

all_tasks = [task1_planning, task2_safety, task3_requirements, task4_hardware, task5_software, task6_verification, task7_compliance]