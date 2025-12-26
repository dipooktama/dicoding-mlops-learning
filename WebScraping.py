from urllib.request import urlopen
from bs4 import BeautifulSoup

# get page
url = "https://hi.dipooktama.com/"
page = urlopen(url)
html = page.read().decode("utf-8")

# create bs4 object
soup = BeautifulSoup(html, "html.parser")

# get page title
print(soup.title)

# find by indexing
start_index = html.find("<title>") + len("<title>")
end_index = html.find("</title>")

title = html[start_index:end_index]
print(title)