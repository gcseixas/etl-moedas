import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

PASTA_DATA = BASE_DIR / 'data'
PASTA_JSON = PASTA_DATA / 'json'
PASTA_CSV = PASTA_DATA / 'csv'








