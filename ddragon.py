import requests
import json
from urllib.parse import urljoin, urlencode
import logging
import index

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

index.setup_logging()

data_dragon_base_url = "https://ddragon.leagueoflegends.com"
language_code = "en_US"

def get_latest_version() -> str:
    versions_path = "api/versions.json"
    url = urljoin(data_dragon_base_url, versions_path)
    try:
        response = requests.get(url)
        versions = json.loads(response.text)
        latest_version = versions[0]
        logger.info(f"Latest Version: {latest_version}")
        return latest_version
    except Exception as e:
        message = f"Error getting latest version"
        logger.error(message)
        raise Exception(message) from e


def main():
    print(get_latest_version())



if __name__ == "__main__":
    main()