from urllib.request import urlopen, Request
from urllib.error import HTTPError
from lxml import html
import json

user_agent = 'Mozilla/5.0'
url = 'https://github.com/cicirello/jacoco-badge-generator/network/dependents'
output_file = 'jacoco-badge-generator.json'

def get():
    try :
        with urlopen(Request(url, headers={'User-Agent' : user_agent})) as response :
            return response.read().decode(response.headers.get_content_charset())
    except HTTPError as e:
        print("ERROR: Failed to retrieve the dependents page!")
        print(e.status)
        print(e.reason)
        print(e.headers)
        print("Exiting....")
        exit(1)

def extract(page):
    tree = html.fromstring(page)
    xpath = '//*[@id="dependents"]/div[1]/div[1]/div/div[1]/a[1]/text()[2]'
    print("Xpath:", xpath)
    count = tree.xpath(xpath)
    count = " ".join(count)
    count = count[:count.find('Repositories')].strip()
    return count

def output(count):
    try:
        with open(output_file, "w") as jsonFile :
            json.dump(count, jsonFile, indent=4, sort_keys=True)
    except IOError:
        print("Error: An error occurred while writing the json file.")
        exit(1)

if __name__ == '__main__':
    response = get()
    message = extract(response)
    ##print("Response:", response)
    print("Extracted:", message)
    output({
        "message" : message,
        "schemaVersion" : 1,
        "label" : "used by",
        "color" : "blue",
        "namedLogo" : "GitHub"
    })
