import networkx as nx
import matplotlib.pyplot as plt

# Создаем граф с несколькими циклами и мостами
edges = [
    (0, 1), (1, 2), (2, 0),  # цикл
    (1, 3),  # мост
    (3, 4), (4, 5), (5, 3),  # цикл
    (3, 6),  # мост
    (6, 7), (7, 8), (8, 6),  # цикл
    (6, 9)  # мост
]

G = nx.Graph()
G.add_edges_from(edges)

pos = nx.spring_layout(G, seed=42)
tin = {}
low = {}
visited = set()
bridges = []
timer = [0]
current_step = [0]
steps = []

# DFS с записью шагов
def dfs_steps(v, parent=None):
    visited.add(v)
    tin[v] = low[v] = timer[0]
    timer[0] += 1
    steps.append(('visit_node', v))

    for u in G.neighbors(v):
        if u == parent:
            continue
        if u not in visited:
            steps.append(('explore_edge', (v, u)))
            dfs_steps(u, v)
            steps.append(('backtrack', (v, u)))
            low[v] = min(low[v], low[u])
            if low[u] > tin[v]:
                bridges.append((v, u))
                steps.append(('bridge', (v, u)))
        else:
            low[v] = min(low[v], tin[u])
            steps.append(('back_edge', (v, u)))

# Запускаем DFS с 0
dfs_steps(0)

visited_nodes = set()
highlighted_edges = set()
found_bridges = set()

# Клик мыши = следующий шаг
def on_click(event):
    if current_step[0] >= len(steps):
        print("Алгоритм завершён.")
        return

    step_type, data = steps[current_step[0]]
    current_step[0] += 1

    if step_type == 'visit_node':
        visited_nodes.add(data)
    elif step_type == 'explore_edge':
        highlighted_edges.add(data)
    elif step_type == 'bridge':
        found_bridges.add(data)
    elif step_type == 'backtrack' or step_type == 'back_edge':
        highlighted_edges.discard(data)

    draw_graph()

# Отрисовка графа
def draw_graph():
    plt.clf()
    nx.draw(G, pos, with_labels=True, node_color='lightgray', edge_color='gray', node_size=900, width=1.5)

    nx.draw_networkx_nodes(G, pos, nodelist=list(visited_nodes), node_color='lightgreen', node_size=900)
    nx.draw_networkx_edges(G, pos, edgelist=list(highlighted_edges), edge_color='orange', width=3)
    nx.draw_networkx_edges(G, pos, edgelist=list(found_bridges), edge_color='red', width=4)

    plt.title("Поиск мостов — нажмите мышью для следующего шага", fontsize=14)
    plt.draw()

fig = plt.figure(figsize=(12, 9))
fig.canvas.mpl_connect('button_press_event', on_click)
draw_graph()
plt.show()
