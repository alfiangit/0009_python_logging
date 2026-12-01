from pathlib import Path

CURR_DIR = Path(__file__).resolve().parent
PROJECT_DIR = Path(__file__).resolve().parent.parent.parent

def generate_file_path(
          ch_folder:str, 
          file_name:str) :
     OUTPUT_DIR = PROJECT_DIR / ch_folder / "output"
     OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
     return str(OUTPUT_DIR / file_name)
