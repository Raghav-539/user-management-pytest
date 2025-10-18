import configparser
from pathlib import Path

cfgFile = 'config.ini'
cfgFileDir = 'config'


config = configparser.ConfigParser()

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE_DIR.joinpath(cfgFileDir).joinpath(cfgFile)

config.read(CONFIG_FILE)

def get_mock_api():
    return config['test']['BASE_URL']


print(get_mock_api())
