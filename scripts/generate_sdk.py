"""Run with the same Python environment that contains openapi-generator-cli[jdk4py]."""
import json
from contextlib import chdir
from openapi_generator_cli import run
from backend.db import ROOT
from backend.main import app

schema = ROOT / "openapi.json"
schema.write_text(json.dumps(app.openapi(), indent=2), encoding="utf-8")
with chdir(ROOT):
    run([
        "generate", "-i", "openapi.json", "-g", "python", "-o", "knowledge_sdk",
        "--additional-properties", "packageName=knowledge_sdk,projectName=knowledge-sdk,hideGenerationTimestamp=true",
        "--global-property", "apiTests=false,modelTests=false",
    ]).check_returncode()
