from duckduckgo_search import DDGS

def search_web(query):
    """Search the web using DuckDuckGo"""
    try:
        results = []
        with DDGS() as ddgs:
            # Use older API syntax that works with current version
            for result in ddgs.text(query):
                results.append({
                    "title": result.get("title", ""),
                    "body": result.get("body", ""),
                    "link": result.get("href", "")
                })
                if len(results) >= 3:  # Limit to 3 results
                    break
        
        # Format results into a single text block
        formatted = "\n".join([f"- {r['title']}: {r['body']}" for r in results])
        return formatted if formatted else "No search results found"
    
    except Exception as e:
        return f"Error searching web: {str(e)}"

def format_search_context(results):
    """Format search results for LLM context"""
    if isinstance(results, str):
        return results
    return "\n".join(results)