#!/usr/bin/env python3
"""
APQC PCF Skill — Quick Reference Utility
Helps navigate the skill's reference files based on task type
"""

SKILL_MAP = {
    "taxonomy": {
        "description": "Full L1-L5 process taxonomy",
        "files": {
            "cat-01-strategy.md": "Category 1: Vision & Strategy",
            "cat-02-03-products-market.md": "Categories 2-3: Products & Market/Sell",
            "cat-04-05-06-delivery-cx.md": "Categories 4-6: Delivery & Customer Service",
            "cat-07-08-hcm-it.md": "Categories 7-8: Human Capital & IT",
            "cat-09-13-finance-risk-capabilities.md": "Categories 9-13: Finance, Risk, Capabilities",
        }
    },
    "integration": {
        "description": "Cross-process flows and handoffs",
        "files": {
            "integration-matrix.md": "Full integration map, broken handoffs, circular loops"
        }
    },
    "measurement": {
        "description": "KPIs and benchmarks",
        "files": {
            "kpis-master.md": "All KPIs by category with benchmark targets"
        }
    },
    "automation": {
        "description": "AI and automation opportunities",
        "files": {
            "ai-automation-map.md": "Automation potential scoring, top 20 priorities, implementation phases"
        }
    },
    "maturity": {
        "description": "Process maturity assessment",
        "files": {
            "maturity-model.md": "5-level model, dimension assessment, improvement roadmaps"
        }
    },
    "templates": {
        "description": "Process documentation templates",
        "files": {
            "../templates/process-templates.md": "7 templates: process doc, gap analysis, business case, VSM, RACI, tech alignment, AI readiness"
        }
    }
}

TASK_TO_FILES = {
    "design org processes": ["taxonomy", "integration", "templates"],
    "gap analysis": ["taxonomy", "integration", "maturity", "measurement"],
    "transformation roadmap": ["maturity", "integration", "automation", "measurement"],
    "write SOP": ["taxonomy", "templates"],
    "select technology": ["taxonomy", "automation", "integration"],
    "automation roadmap": ["automation", "integration", "maturity"],
    "design KPIs": ["measurement", "taxonomy"],
    "process improvement": ["maturity", "measurement", "integration"],
    "org design": ["taxonomy", "integration", "templates"],
    "enterprise architecture": ["taxonomy", "integration", "automation"],
}

if __name__ == "__main__":
    print("APQC PCF Skill — Reference File Map")
    print("=" * 50)
    for key, val in SKILL_MAP.items():
        print(f"\n[{key.upper()}] {val['description']}")
        for fname, desc in val['files'].items():
            print(f"  • references/{fname}")
            print(f"    {desc}")
    
    print("\n" + "=" * 50)
    print("TASK → FILE MAPPING")
    for task, file_keys in TASK_TO_FILES.items():
        print(f"\nTask: '{task}'")
        print(f"  Load: {', '.join(file_keys)}")
