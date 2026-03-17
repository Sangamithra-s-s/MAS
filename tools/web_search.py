import os
from tavily import TavilyClient

def web_search(query):
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key or api_key == "your_tavily_api_key_here":
        return f"[Mock Web Search Result for query: {query}]"
        
    try:
        tavily = TavilyClient(api_key=api_key)
        response = tavily.search(query=query, search_depth="basic")
        
        results = ""
        for item in response.get("results", []):
            results += f"- {item['title']}: {item['content']} ({item['url']})\n"
        return results
    except Exception as e:
        return f"Error making Web Search: {str(e)}"
