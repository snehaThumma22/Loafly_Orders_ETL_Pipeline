## PROJECT OVERVIEW
A modular ETL pipeline that extracts daily bakery orders, cleans and 
transforms order data, applies discounts and saves the orders through 
a simulated API with retry mechanisms and exception handling.

## VIRTUAL ENVIRONMENT
- Create a virtual enviroment for this project.
    `python -m venv virtual_env_name`

- Activate the virutal environment.
    For Windows:
      `.\virtual_env_name/Scripts/activate`
    For Mac/Linux:
      `source virtual_env_name/bin/activate`

## INSTALL DEPENDENCIES
- All dependencies are listed in requirements.txt
- This projects used only Python Standard library modules.
    `pip install -r requirements.txt`

## API KEY CONFIGURATION
- Copy this env.example to .env and fill in the real value.
- Replace the placeholder value of `LOAFLY_API_KEY` with your api key.
- Do not commit the `.env` to Git.


## RUNNING THE PIPELINE
- The entry point of the pipeline is `run_pipeline.py`
- Run this command from the project root: `python run_pipeline.py`



