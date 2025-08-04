
from mcp.server.fastmcp import FastMCP
from typing import List, Dict
import requests
from bs4 import BeautifulSoup
import urllib

mcp = FastMCP('ddg-search',     host='0.0.0.0',
    port=8050)

@mcp.tool()
def search(query: str)->List[Dict]:
    """Provides top 5 search results for a given query"""
    encoded  =  urllib.parse.quote(query)
    url = f'https://html.duckduckgo.com/html/?q={encoded}'
    headers ={
    "User-Agent": "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}
    res = requests.get(url=url, headers=headers)
    soup  =  BeautifulSoup(res.text, 'html.parser')
    results = []

    for i, result in enumerate(soup.find_all('div', class_='result'), start=1):

        if i > 5:
            break

        title_tag=result.find('a', class_='result__a')
        if not title_tag:
            continue
        link= title_tag['href'] #result.find('a', class_='result__url')
        snippet = result.find('a', class_='result__snippet')
        desc = snippet.text.strip() if snippet else 'No Description'
        results.append({
            'id':i,
            'link': link,
            'search_description':desc
        })
    return results

if __name__ == "__main__":
    mcp.run(transport='stdio') #or sse

