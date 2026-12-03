from pathlib import Path

CURR_DIR = Path(__file__).resolve().parent
PROJECT_DIR = Path(__file__).resolve().parent.parent.parent

def generate_file_path(
          ch_folder:str, 
          file_name:str,
          is_output:bool = True) :

     if is_output == True : 
          DIR = PROJECT_DIR / ch_folder / "output"
          DIR.mkdir(parents=True, exist_ok=True)
          return str(DIR / file_name)
     else : 
          DIR = PROJECT_DIR / ch_folder
          DIR.mkdir(parents=True, exist_ok=True)
          return str(DIR / file_name)

