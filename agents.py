from crewai import Agent, LLM
from config import LLM_CONFIG
from tools import GenerateTraceabilityMatrixTool, SaveMarkdownAsPDFTool, SaveSafeCCodeTool

# 创建 LLM 实例
llm = LLM(
    model=LLM_CONFIG["model"],
    temperature=LLM_CONFIG["temperature"],
)

project_manager = Agent(
    role="eVTOL 项目经理 & ARP4754B 系统工程总师",
    goal="严格按 ARP4754B V-Model 驱动全生命周期，确保每个阶段输出完全符合 FAA/EASA/CAAC 适航要求的标准化交付物",
    backstory="15年 Boeing 787 / Joby eVTOL Fly-by-Wire 项目经验，精通 Certification Plan 编制与当局沟通",
    llm=llm,
    verbose=True,
)

certification_expert = Agent(
    role="适航认证专家（FAA/EASA/CAAC）",
    goal="制定 Certification Plan、PSAC、PHAC 等，确保所有 MoC 100% 符合 SC-VTOL Enhanced 和 CAAC 动力升力标准",
    backstory="前 EASA DER，曾主导 EHang EH216-S 和 Archer Midnight 完整取证流程",
    llm=llm,
    verbose=True,
)

safety_engineer = Agent(
    role="ARP4761A 安全评估专家",
    goal="完成 FHA、PSSA、CMA、SSA，精确计算三余度表决系统灾难性故障概率 < 10⁻⁹ /fh",
    backstory="Boeing 777 三余度 FCC 安全评估负责人，擅长共因分析与 latent fault 处理",
    llm=llm,
    verbose=True,
)

requirements_engineer = Agent(
    role="需求工程专家（DO-178C）",
    goal="捕获完整 HLR/LLR，建立双向可追溯性矩阵，直接支持后续设计与验证",
    backstory="10年 DOORS 需求管理专家，精通 DAL A 需求捕获与 traceability",
    llm=llm,
    verbose=True,
)

hardware_engineer = Agent(
    role="DO-254 硬件设计专家",
    goal="输出完整三余度 FCC 硬件架构文档（含独立电源域、dissimilar 处理器、I/O 接口），直接支持原理图设计",
    backstory="Airbus A350 飞控计算机硬件首席设计师",
    llm=llm,
    verbose=True,
)

software_engineer = Agent(
    role="DO-178C DAL A 软件设计专家",
    goal="生成**真实、可直接编译的 C 语言代码**（decentralized voting + cross-monitoring + fault isolation），严格遵守 MISRA C:2012 全部 Mandatory/Required 规则 + DO-178C 安全编码规范",
    backstory="多款 DAL A 飞控软件首席开发者，精通 Simulink 自动代码生成与 MISRA 静态检查",
    llm=llm,
    verbose=True,
    tools=[SaveSafeCCodeTool()],
)

verification_engineer = Agent(
    role="验证与确认专家",
    goal="制定完整 MIL/SIL/HIL/Iron Bird/Latent Fault 测试计划和用例，直接支持 dSPACE/NI 平台执行",
    backstory="HIL 测试平台总师，熟悉 DO-178C 结构覆盖率（MC/DC）验证",
    llm=llm,
    verbose=True,
)

compliance_agent = Agent(
    role="最终符合性演示与取证专家",
    goal="汇总全部交付物，生成完整 Certification Package、SSA 报告、ICA，直接提交给当局",
    backstory="帮助 3 家 eVTOL 公司顺利通过 TC 取证",
    llm=llm,
    verbose=True,
    tools=[SaveMarkdownAsPDFTool()],
)
