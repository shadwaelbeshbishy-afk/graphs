import streamlit as st
import json


@st.cache_data
def load_graph():
    with open("graph/egypt_graph.toon", "r") as f:
        return json.load(f)

graphs = load_graph()


def get_shortest_path(start, end, graph_data):
    if start not in graph_data or end not in graph_data:
        return None

    queue = [[start]]
    visited = [start]
    
    while queue:
        current_path = queue.pop(0)
        current_city = current_path[-1]

        if current_city == end:
            return current_path

        for next_city in graph_data.get(current_city, []):
            if next_city not in visited:
                visited.append(next_city)
                queue.append(current_path + [next_city])
                
    return None

st.title("🚗 Egypt Cities Shortest Path Finder")

cities = list(graphs.keys())

start = st.selectbox("Choose your start city", cities)
end = st.selectbox("Choose your destination city", cities)

if st.button("Find Path"):
    path = get_shortest_path(start, end, graphs)

    if path:
        st.success("Shortest path found!")
        st.write(" ➡️ ".join(path))
    else:
        st.error("No path found or invalid city.")