import copy
from schema import BASE_SCHEMA

def create_empty_account(account_id):
    memo = copy.deepcopy(BASE_SCHEMA)
    memo["account_id"] = account_id
    return memo