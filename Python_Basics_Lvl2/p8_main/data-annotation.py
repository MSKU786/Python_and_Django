import requests
from bs4 import BeautifulSoup

def get_table_rows(url: str):
    html = requests.get(url, timeout=10).text
    soup = BeautifulSoup(html, "html.parser")
    rows = []
    for tr in soup.find_all("tr"):
        cells = [td.get_text(strip=True) for td in tr.find_all("td")]
        if cells:
            rows.append(cells)
    return rows


def print_secret_message(url: str) -> None:
  
    grid = {}
    for row in get_table_rows(url):
        try:
            x, char, y = int(row[0]), row[1], int(row[2])
        except (ValueError, IndexError):
            continue                     # skip the header row
        grid[(x, y)] = char

    if not grid:
        return

    max_x = max(x for x, _ in grid)
    max_y = max(y for _, y in grid)


    for y in range(max_y, -1, -1):
        line = "".join(grid.get((x, y), " ") for x in range(max_x + 1))
        print(line)


print_secret_message("https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub")