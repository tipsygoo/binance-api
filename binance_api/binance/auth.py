import os

from dotenv import load_dotenv
load_dotenv()

def getenv(num: int) -> str:
    """_summary_

    Parameters
    ----------
    num : _type_
        _description_

    Returns
    -------
    str
        _description_
    """
    return os.getenv('APP_VERSION')

print(getenv(10))