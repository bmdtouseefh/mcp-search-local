
from mcp.server.fastmcp import FastMCP
from typing import List, Dict
from ddgs import DDGS

from langchain_community.document_loaders import WebBaseLoader 

mcp = FastMCP('ddg-search',     host='0.0.0.0',
    port=8050)

@mcp.tool()

def search(query: str)->List:
    """Provides top 5 search results for a given query"""
    results = DDGS().text(query, max_results=1)
    urls = []
    urls.extend(result['href'] for result  in results)
    loader = WebBaseLoader(urls)
    docs = []
    for doc in loader.lazy_load():
        docs.append(doc)
    return docs



if __name__ == "__main__":
    mcp.run(transport='stdio') #or sse

