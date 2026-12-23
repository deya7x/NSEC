import streamlit as st
import networkx as nx
from st_sigma import sigma_graph

st.title("Network Graph Demo")

G = nx.DiGraph()
G.add_node("A", color="red")
G.add_node("B")
G.add_node("C")
G.add_node("D")
G.add_edge("A", "B")
G.add_edge("A", "C")
G.add_edge("C", "B")
G.add_edge("B", "D")



sigma_graph(G,  key="my-graph")








# Render directly
# sigma_graph(G, layout="forceatlas2", key="karate", theme="humanistic")