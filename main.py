import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
# --- 1. Synthetic Data Generation ---
# Number of countries
num_countries = 20
# Generate random GDP growth rates
np.random.seed(42) # for reproducibility
gdp_growth = np.random.uniform(0.01, 0.05, num_countries)
# Generate random trade volumes between countries
trade_matrix = np.random.randint(100, 1000, size=(num_countries, num_countries))
np.fill_diagonal(trade_matrix, 0) # No self-trade
# Create a DataFrame for GDP growth
gdp_df = pd.DataFrame({'Country': [f'Country {i+1}' for i in range(num_countries)],
                       'GDP Growth': gdp_growth})
# Create a DataFrame for trade volumes (needs to be converted to a long format)
trade_df = pd.DataFrame(trade_matrix)
trade_df['Country'] = [f'Country {i+1}' for i in range(num_countries)]
trade_df = trade_df.melt(id_vars='Country', var_name='Partner Country', value_name='Trade Volume')
# --- 2. Data Cleaning and Preparation for Network Visualization ---
# Filter out insignificant trade volumes (optional)
trade_df = trade_df[trade_df['Trade Volume'] > 200]
# --- 3. Network Visualization ---
# Create a graph using NetworkX
graph = nx.Graph()
# Add nodes (countries)
for country in gdp_df['Country']:
    graph.add_node(country, gdp_growth=gdp_df[gdp_df['Country'] == country]['GDP Growth'].iloc[0])
# Add edges (trade links), weighted by trade volume
for index, row in trade_df.iterrows():
    graph.add_edge(row['Country'], row['Partner Country'], weight=row['Trade Volume'])
# Node size based on GDP growth
node_sizes = [data['gdp_growth'] * 1000 for node, data in graph.nodes(data=True)]
# Edge width based on trade volume
edge_widths = [data['weight'] / 100 for u, v, data in graph.edges(data=True)]
# Draw the graph
plt.figure(figsize=(12, 12))
pos = nx.spring_layout(graph)  # You can experiment with other layouts
nx.draw(graph, pos, with_labels=True, node_size=node_sizes, width=edge_widths, node_color=node_sizes, cmap=plt.cm.YlGn)
plt.title('Global Economic Interdependencies: Trade Flows and GDP Growth')
plt.savefig('economic_network.png')
print("Plot saved to economic_network.png")
plt.show()