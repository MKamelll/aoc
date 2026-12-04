import 'dart:io';
import 'dart:math';

int countSquaresWithRotation(List<Point> points) {
  int count = 0;
  for (int i = 0; i < points.length; i++) {
    final (x1, y1) = (points[i].x, points[i].y);
    for (int j = 0; j < points.length; j++) {
      if (i == j) continue;
      final (x2, y2) = (points[j].x, points[j].y);
      final dx = x2 - x1;
      final dy = y2 - y1;
      final p3 = Point(x2 - dy, y2 + dx);
      final p4 = Point(x1 - dy, y1 + dx);
      if (points.contains(p3) && points.contains(p4)) {
        count++;
      }
    }
  }
  return count ~/ 4;
}

int countSquaresAligned(List<Point> points) {
  int count = 0;
  for (int i = 0; i < points.length; i++) {
    final (x1, y1) = (points[i].x, points[i].y);
    for (int j = i + 1; j < points.length; j++) {
      if (i == j) continue;
      final (x2, y2) = (points[j].x, points[j].y);
      final dx = (x2 - x1).abs();
      final dy = (y2 - y1).abs();
      if (dx > 0 && dx == dy) {
        if (points.contains(Point(x1, y2)) && points.contains(Point(x2, y1))) {
          count++;
        }
      }
    }
  }
  return count ~/ 2;
}

int solve_1(List<String> lines) {
  final List<Point> treesCords = [];
  for (int i = 0; i < lines.length; i++) {
    for (int j = 0; j < lines[i].length; j++) {
      if (lines[i][j] == "#") {
        treesCords.add(Point(i, j));
      }
    }
  }
  return countSquaresAligned(treesCords);
}

int solve_2(List<String> lines) {
  final List<Point> treesCords = [];
  for (int i = 0; i < lines.length; i++) {
    for (int j = 0; j < lines[i].length; j++) {
      if (lines[i][j] == "#") {
        treesCords.add(Point(i, j));
      }
    }
  }
  return countSquaresWithRotation(treesCords);
}

void main(params) {
  var lines = File("input.txt").readAsLinesSync();
  print(solve_2(lines));
}
