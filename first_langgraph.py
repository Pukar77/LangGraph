# It consist of 2,3 nodes. One node is used to calculate interest where as another node is used to convert the amount in nepelease currency.
from typing import TypedDict

class PortfolioState(TypedDict):
    amount_usd:float
    total_usd:float
    total_npr:float
    
def calc_total(state:PortfolioState) ->PortfolioState:
    state['total_usd']= state['amount_usd'] * 1.08
    return state
 
 
def convert_to_npr(state:PortfolioState) ->PortfolioState:
    state['total_npr'] = state['total_usd']*168
    return state

from langgraph.graph import StateGraph, START, END

builder = StateGraph(PortfolioState)
builder.add_node("calc_total_node", calc_total)
builder.add_node("convert_to_npr_node", convert_to_npr)

builder.add_edge(START, "calc_total_node")
builder.add_edge("calc_total_node", "convert_to_npr_node")
builder.add_edge("convert_to_npr_node", END)

graph = builder.compile()
#for displaying graph (can use notebook for this)
# from IPython.display import Image, display

# display(Image(graph.get_graph().draw_mermaid_png()))

result = graph.invoke({"amount_usd":1000})
print(result) 


