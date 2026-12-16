import 'dart:collection';
import 'dart:io';
import 'dart:math';

int solve_1(List<String> lines) {
  var graph = HashMap<int, Set>();
  for (var line in lines) {
    var [light, connections] = line.split("-");
    for (var conn in connections.split(",")) {
      graph.putIfAbsent(int.parse(light), () => Set()).add(int.parse(conn));
      graph.putIfAbsent(int.parse(conn), () => Set()).add(int.parse(light));
    }
  }
  var corners = [
    for (var entry in graph.entries)
      if (entry.value.length == 2) entry.key,
  ];
  var n = sqrt(graph.keys.length).toInt();
  var target_dist = n - 1;
  var bfs = (int start) {
    var dist = {start: 0};
    var queue = Queue<int>();
    queue.add(start);
    while (queue.isNotEmpty) {
      var curr = queue.removeFirst();
      var neigbours = graph[curr];
      if (neigbours != null) {
        for (var next in neigbours) {
          if (!dist.containsKey(next)) {
            dist[next] = dist[curr]! + 1;
            queue.add(next);
          }
        }
      }
    }
    return dist;
  };
  var corner_dists = [for (var corner in corners) bfs(corner)];
  for (var node in graph.keys) {
    if (corner_dists.every((d) => d[node] == target_dist)) {
      return node;
    }
  }
  return -1;
}

(int, List<List<int>>) graphToGrid(Map<int, Set<int>> graph) {
  int n = sqrt(graph.keys.length).toInt();
  var grid = List.generate(n, (_) => List.filled(n, 0));
  var placed = <int>{};
  int topLeft = graph.entries.firstWhere((e) => e.value.length == 2).key;
  grid[0][0] = topLeft;
  placed.add(topLeft);
  for (int c = 1; c < n; c++) {
    int prev = grid[0][c - 1];
    var candidates = graph[prev]!
        .where((node) => !placed.contains(node))
        .toList();
    candidates.sort((a, b) => graph[a]!.length.compareTo(graph[b]!.length));
    int next = candidates.first;
    grid[0][c] = next;
    placed.add(next);
  }

  for (int r = 1; r < n; r++) {
    for (int c = 0; c < n; c++) {
      int above = grid[r - 1][c];
      int below = graph[above]!.firstWhere((node) => !placed.contains(node));
      grid[r][c] = below;
      placed.add(below);
    }
  }

  return (n, grid);
}

(int, int) solve_2(List<String> lines) {
  var graph = Map<int, Set<int>>();
  for (var line in lines) {
    var [light, connections] = line.split("-");
    for (var conn in connections.split(",")) {
      graph.putIfAbsent(int.parse(light), () => Set()).add(int.parse(conn));
      graph.putIfAbsent(int.parse(conn), () => Set()).add(int.parse(light));
    }
  }
  var (n, grid) = graphToGrid(graph);
  var pos = <int, (int, int)>{};
  for (int r = 0; r < n; r++) {
    for (int c = 0; c < n; c++) {
      var values = [1, 2, 3, 2026];
      if (values.contains(grid[r][c])) {
        pos[grid[r][c]] = (r, c);
      }
    }
  }
  List<(int, int)> getTransformations((int, int) p) {
    var (r, c) = p;
    return [
      (r, c),
      (r, -c),
      (-r, c),
      (-r, -c),
      (c, r),
      (c, -r),
      (-c, r),
      (-c, -r),
    ];
  }

  var t1 = getTransformations(pos[1]!);
  var t2 = getTransformations(pos[2]!);
  var t3 = getTransformations(pos[3]!);
  var t2026 = getTransformations(pos[2026]!);

  var target_1 = (47, 30);
  var target_2 = (29, 59);
  var target_3 = (56, 35);

  for (int i = 0; i < 8; i++) {
    int dx = target_1.$1 - t1[i].$1;
    int dy = target_1.$2 - t1[i].$2;
    bool match2 =
        (t2[i].$1 + dx == target_2.$1) && (t2[i].$2 + dy == target_2.$2);
    bool match3 =
        (t3[i].$1 + dx == target_3.$1) && (t3[i].$2 + dy == target_3.$2);
    if (match2 && match3) {
      return (t2026[i].$1 + dx, t2026[i].$2 + dy);
    }
  }
  return (-1, -1);
}

void main(params) {
  var lines = File("input.txt").readAsLinesSync();
  print(solve_2(lines));
}
