import os
from typing import TypedDict

#creating the state first
class pipelinestate(TypedDict):
    raw_input: str
    edited_text: str
    script_text: str
    final_output: str

#creating our nodes
from langchain_groq import ChatGroq 
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.7)

def editor_node(state :pipelinestate) -> dict:
    """Stage 1: Cleans up grammar, removes typos, and refines the tone."""
    print("\n--- [Stage 1] Executing Editor Node ---")

    prompt = (
        "You are an expert copyeditor. Clean up the following raw text. "
        "Fix any grammatical errors, spelling mistakes, and smooth out the transition flow "
        "while keeping the core message intact. Return only the edited text.\n\n"
        f"Text:\n{state['raw_input']}"
    )
    response = llm.invoke(prompt)

    return {"edited_text" : response.content.strip()}

def scriptwriter_node(state: pipelinestate) -> dict:
    """Stage 2: Formats the clean text into an engaging video script style."""
    print("\n--- [Stage 2] Executing Scriptwriter Node ---")
    
    prompt = (
        "You are a charismatic YouTube content creator. Take this edited text and transform "
        "it into a highly engaging, punchy, conversational video script hook. Make it sound "
        "like a real person speaking passionately. Return only the script content.\n\n"
        f"Edited Text:\n{state['edited_text']}"
    )
    
    response = llm.invoke(prompt)
    return {"script_text": response.content.strip()}
def _contains_telugu_script(text: str) -> bool:
    """Return True if text contains any Telugu Unicode script characters."""
    return any("\u0c00" <= ch <= "\u0c7f" for ch in text)


def translator_node(state: pipelinestate) -> dict:
    """Stage 3: Translates the script into natural flowing Romanized Tenglish."""
    print("\n--- [Stage 3] Executing Tenglish Translator Node ---")

    base_prompt = (
        "You are an expert content localizer for the Indian market. Take the following script "
        "and convert it into natural, flowing 'Tenglish' (Telugu spoken words written strictly in the English/Latin alphabet, mixed naturally with English). "
        "STRICT SCRIPT RULE: Use ONLY English/Latin letters (A-Z, a-z), numbers, and standard punctuation. "
        "Do NOT use ANY Telugu script / Telugu Unicode characters (Unicode range U+0C00–U+0C7F). "
        "Write every Telugu word phonetically using English letters (for example: 'Guys, ee AI agents gurinchi okasari alochinchandi — ivi chala powerful ga work chestayi!'). "
        "Do not simply translate it sentence-by-sentence or repeat information. Alternate comfortably between Romanized Telugu and English phrases just like "
        "an intellectual tech educator would speak naturally on a live stream. Keep the energy high! "
        "Return only the final Romanized Tenglish text.\n\n"
        f"Script:\n{state['script_text']}"
    )

    prompt = base_prompt
    output = ""
    for attempt in range(3):
        response = llm.invoke(prompt)
        output = response.content.strip()
        if not _contains_telugu_script(output):
            return {"final_output": output}
        prompt = (
            f"{base_prompt}\n\n"
            "CORRECTION: Your previous output included Telugu script characters. "
            "Rewrite it completely using ONLY the English alphabet (Romanized Tenglish) with ZERO Telugu script characters."
        )

    raise ValueError("Translator failed to produce Romanized Tenglish without Telugu script characters.")

#now your state and nodes are ready and now it is time to create the graph 
#and for creating the graph you have to connect tese nodes and for that you have 
#to use the edges 
#edges are very important to create the workflows 
from langgraph.graph import StateGraph , START , END 
#create the graph
graph = StateGraph(pipelinestate)

#add the nodes in our graph 

graph.add_node("editor",editor_node)
graph.add_node("scriptwriter",scriptwriter_node)
graph.add_node("translator",translator_node)


#Add edges (sequential - one after another)

graph.add_edge(START,"editor")
graph.add_edge('editor',"scriptwriter")
graph.add_edge('scriptwriter',"translator")
graph.add_edge('translator',END)

#compile the graph 
app = graph.compile()

result = app.invoke({
    "raw_input" :"AI agents are the future of tech. They can think, plan, and act on their own. LangGraph helps you build these agents with proper control and memory."
})

#output 
print("your result are : - \n\n")
print(result['final_output'])