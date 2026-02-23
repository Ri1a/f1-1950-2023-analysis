import kaggle

kaggle.api.authenticate()

kaggle.api.dataset_download_files('rohanrao/formula-1-world-championship-1950-2020', path='./data/raw', unzip=True)
