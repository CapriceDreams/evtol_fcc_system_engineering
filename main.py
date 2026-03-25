from crew import evtol_fcc_crew
from config import OUTPUT_DIR
import os

if __name__ == "__main__":
    print("🚀 eVTOL 三余度 FCC 表决系统 CrewAI v2.0 项目启动...")
    print(f"所有交付物将保存在：{os.path.abspath(OUTPUT_DIR)}")

    result = evtol_fcc_crew.kickoff(inputs={
        "project_name": "eVTOL 三余度飞控计算机表决系统 v2.0",
        "aircraft_type": "Powered-Lift eVTOL（<5700kg, 载客）",
        "target_authority": "CAAC + EASA SC-VTOL Enhanced",
        "system_description": "三余度去中心化表决架构 + 交叉监控 + 独立电源域 + dissimilar 硬件/软件",
    })

    print("✅ 项目全部完成！")
    print(f"最终交付包位置：{OUTPUT_DIR}")
    print(result)