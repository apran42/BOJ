#  **************************************************************************  #
#                                                                              #
#                                                       :::    :::    :::      #
#    Problem Number: 1916                              :+:    :+:      :+:     #
#                                                     +:+    +:+        +:+    #
#    By: flyingdisc1 <boj.kr/u/flyingdisc1>          +#+    +#+          +#+   #
#                                                   +#+      +#+        +#+    #
#    https://boj.kr/1916                           #+#        #+#      #+#     #
#    Solved: 2026/04/23 22:52:46 by flyingdisc1   ###          ###   ##.kr     #
#                                                                              #
#  **************************************************************************  #
import sys
from heapq import heappop, heappush

def dijkstra(length, start, graph):
    dist = [float('INF')] * (length+1)
    # 시작 정점
    dist[start] = 0

    queue = []
    heappush(queue, (0, start))
    while queue:
        d, now = heappop(queue)
        if dist[now] < d:
            continue
        for i in graph[now]:
            cost = d + i[1]
            if cost < dist[i[0]]:
                dist[i[0]] = cost
                heappush(queue, (cost, i[0]))

    return dist

city = int(sys.stdin.readline())
bus = int(sys.stdin.readline())
graph = [[] for _ in range(city + 1)]
for _ in range(bus):
    s, e, w = map(int, sys.stdin.readline().split())
    graph[s].append((e, w))

start, end = map(int, sys.stdin.readline().split())
li = dijkstra(city, start, graph)
sys.stdout.write(str(li[end]))