"""Independent check that a JSON list of edge lists is a set of edge-disjoint Hoffman-Singleton graphs in K_50.
By Hoffman-Singleton (1960), a 7-regular graph on 50 vertices with girth 5 is unique; we also give an explicit isomorphism. No shared code with the search."""
import json,sys,itertools
import networkx as nx
C=json.load(open(sys.argv[1])); std=nx.hoffman_singleton_graph(); seen=set()
for i,c in enumerate(C):
    e={frozenset(x) for x in c}; assert len(c)==len(e)==175 and all(len(x)==2 and x<=set(range(50)) for x in e)
    assert not e&seen,'edge used twice'; seen|=e
    G=nx.Graph([tuple(x) for x in e]); assert G.number_of_nodes()==50 and set(dict(G.degree()).values())=={7}
    for a,b in itertools.combinations(range(50),2): assert len(set(G[a])&set(G[b]))==(0 if G.has_edge(a,b) else 1)
    m=nx.isomorphism.GraphMatcher(G,std); assert m.is_isomorphic(); f=m.mapping
    assert {frozenset((f[a],f[b])) for a,b in G.edges}=={frozenset(x) for x in std.edges}
    print('copy',i+1,'is Hoffman-Singleton, disjoint from earlier copies')
print('VERIFIED:',len(C),'edge-disjoint copies,',len(seen),'of 1225 edges')
