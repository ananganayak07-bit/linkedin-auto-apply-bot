"""
Job Application Bot Runner
Runs all three job application bots: LinkedIn, Indeed, and Naukri
"""

import os
import sys
import subprocess
from pathlib import Path

def run_bot(bot_name, script_path, description):
    """Run a single bot and handle errors"""
    print(f"\n{'='*60}")
    print(f"🤖 Starting {bot_name} Bot")
    print(f"📝 {description}")
    print(f"{'='*60}\n")
    
    try:
        if os.path.exists(script_path):
            subprocess.run([sys.executable, script_path], check=False)
        else:
            print(f"❌ Script not found: {script_path}")
            return False
    except Exception as e:
        print(f"❌ Error running {bot_name}: {str(e)}")
        return False
    
    return True

def main():
    base_path = Path(__file__).parent
    
    bots = [
        {
            "name": "LinkedIn",
            "script": base_path / "Auto_job_applier_linkedIn" / "runAiBot.py",
            "description": "Searching for Data Analyst positions on LinkedIn with AI-powered application"

        },
        {
            "name": "Indeed",
            "script": base_path / "indeed_bot" / "indeed_bot.py",
            "description": "Applying to Data Analyst jobs on Indeed India"
        },
        {
            "name": "Naukri",
            "script": base_path / "Naukri-autoapply-bot" / "Naukri-Mozilla.py",
            "description": "Applying to Data Analyst roles on Naukri.com"
        }
    ]
    
    print("\n" + "="*60)
    print("🚀 JOB APPLICATION BOT RUNNER")
    print("Applying for Data Analyst positions")
    print("="*60)
    
    results = {}
    for bot in bots:
        results[bot["name"]] = run_bot(
            bot["name"],
            str(bot["script"]),
            bot["description"]
        )
    
    # Print summary
    print(f"\n{'='*60}")
    print("📊 EXECUTION SUMMARY")
    print(f"{'='*60}")
    for bot_name, success in results.items():
        status = "✅ Completed" if success else "❌ Failed/Skipped"
        print(f"{bot_name:15} - {status}")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    main()
