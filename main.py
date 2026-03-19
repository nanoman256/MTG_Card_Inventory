from optparse import OptionParser

import binder
import requests
import api_calls

import parse_json

from parse_json import search_by_name, build_index

def main():
    #api_calls.get_bulk_data()
    data = parse_json.parse_json()
    name_index, type_index = build_index(data)
    print(search_by_name("Black Lotus", name_index))

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
