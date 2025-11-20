def biggest_descendent(graph, root, value):
    biggest = {}
    
    def dfs(node
        max_value = value[node]
        children = graph.neighbors(node)
        for child in children:
            child_max = dfs(child)
            max_value = max(max_value, child_max)
        biggest[node] = max_value
        
        return max_value
    dfs(root)
    
    return biggest
