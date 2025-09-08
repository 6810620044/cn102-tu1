#
# FILE: captial.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# Sources: https://github.com/mledoze/countries
import csv

# Format of "countries.csv":
#     "NAMES","2-letter country code","captital"
#
# where "NAMES" is a string of
#     "common name,official name,native official name,native common name"

filename = "countries.csv"

try:
    with open(filename, encoding='utf-8') as file:
        data = []
        country_codes = []
        for row in csv.reader(file):
            if row[0] == 'name':
                pass
            else:
                name = row[0].split(',')
                data.append((name[0],name[1],row[1],row[2]))
                country_codes.append(row[1])
except IOError:
    print("Missing file: {filename}")

# "data" is now a list of tuples:
#    => ( common name, official name, 2-letter country code,capital )

# "country_codes" is now a list of country codes.

# ===================
# Add your code here.

