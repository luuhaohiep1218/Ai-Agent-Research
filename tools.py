from langchain_community.tools import WikipediaQueryRun,DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import Tool
from datetime import datetime 

search=DuckDuckGoSearchRun()
search_tool=Tool(
    name="Search",
    func=search.run,
    description="useful for when you need to answer questions about current events",
)

api_wrapper=WikipediaAPIWrapper(top_k_results=1,doc_content_chars_max=100)
wiki_tool=WikipediaQueryRun(api_wrapper=api_wrapper)



def save_to_file(data:str,filename:str="research.txt"):
    timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_data=f"------ Research Output ------/nTimestamp: {timestamp}\n{data}\n\n"

    with open(filename,"a" ,encoding="utf-8") as f:
        f.write(formatted_data) 
    
    return f"Data saved to {filename}"

save_tool=Tool(
    name="save_text_to_file",
    func=save_to_file,
    description="useful for when you need to save data to a file",
)    