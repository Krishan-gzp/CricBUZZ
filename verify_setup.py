#!/usr/bin/env python3
"""
CricBUZZ LiveStats - Quick Start Verification Script
Verifies all components are properly configured.
"""

import os
import sys
from pathlib import Path

def check_files():
    """Verify all required files exist."""
    required_files = [
        "app.py",
        "requirements.txt",
        "README.md",
        ".env",
        ".env.example",
        "database/supabase_setup.sql",
        "pages/home.py",
        "pages/live_matches.py",
        "pages/top_stats.py",
        "pages/sql_queries.py",
        "pages/crud_operations.py",
        "utils/cricbuzz_api.py",
        "utils/db_connection.py",
        "utils/sql_analytics.py",
        "utils/rapidapi_snippets.py",
    ]

    print("📋 Checking project files...")
    missing = []
    for file in required_files:
        if Path(file).exists():
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} (MISSING)")
            missing.append(file)

    return len(missing) == 0

def check_env():
    """Verify environment variables are configured."""
    print("\n🔑 Checking environment variables...")
    required_env = [
        "CRICBUZZ_API_KEY",
        "CRICBUZZ_API_HOST",
        "SUPABASE_URL",
        "SUPABASE_PUBLISHABLE_KEY",
    ]

    missing = []
    for var in required_env:
        value = os.getenv(var)
        if value and value != "your_value":
            print(f"  ✅ {var} configured")
        else:
            print(f"  ⚠️  {var} missing or default")
            missing.append(var)

    return len(missing) == 0

def check_imports():
    """Verify Python imports work."""
    print("\n📦 Checking Python imports...")
    try:
        import streamlit
        print("  ✅ streamlit")
    except ImportError:
        print("  ❌ streamlit (run: pip install -r requirements.txt)")
        return False

    try:
        import pandas
        print("  ✅ pandas")
    except ImportError:
        print("  ❌ pandas (run: pip install -r requirements.txt)")
        return False

    try:
        import psycopg2
        print("  ✅ psycopg2")
    except ImportError:
        print("  ❌ psycopg2 (run: pip install -r requirements.txt)")
        return False

    return True

def main():
    """Run all checks."""
    print("🏏 CricBUZZ LiveStats - Setup Verification\n")
    print("=" * 50)

    files_ok = check_files()
    env_ok = check_env()
    imports_ok = check_imports()

    print("\n" + "=" * 50)

    if files_ok and imports_ok:
        print("\n✅ Setup looks good!")
        print("\nNext steps:")
        print("1. Update .env with your Supabase credentials if needed")
        print("2. Run: streamlit run app.py")
        print("3. Open http://localhost:8501 in your browser")
        return 0
    else:
        print("\n❌ Please fix the issues above:")
        if not files_ok:
            print("- Ensure all project files are in place")
        if not imports_ok:
            print("- Run: pip install -r requirements.txt")
        if not env_ok:
            print("- Update .env with your API keys and credentials")
        return 1

if __name__ == "__main__":
    sys.exit(main())
