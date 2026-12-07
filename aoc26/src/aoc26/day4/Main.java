package aoc26.day4;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Collections;

public class Main {
    public static Boolean repeats_every(String barcode, int size) {
        var pattern = new ArrayList<>(Collections.nCopies(size, "?"));
        for (int i = 0; i < barcode.length(); i++) {
            var color = barcode.charAt(i);
            if (color == '?') {
                continue;
            }
            var slot = i % size;
            if (pattern.get(slot).equals("?")) {
                pattern.set(slot, String.valueOf(color));
            } else if (!pattern.get(slot).equals(String.valueOf(color))) {
                return false;
            }
        }
        return true;
    }

    public static Integer shortest_ins(String barcode) {
        for (int j = 1; j < barcode.length(); j++) {
            if (repeats_every(barcode, j)) {
                return j;
            }
        }
        return barcode.length();
    }

    public static int solve_1(ArrayList<String> lines) {
        var lengths = new ArrayList<Integer>();
        for (int i = 0; i < lines.size(); i++) {
            var barcode = lines.get(i);
            lengths.add(shortest_ins(barcode));
        }
        return lengths.stream().mapToInt(Integer::intValue).sum();
    }

    public static int solve_2(ArrayList<String> lines) {
        var barcode = String.join("", lines);
        return shortest_ins(barcode);
    }

    public static void main(String[] args) {
        var path = Path.of("input.txt");
        var lines = new ArrayList<String>();
        try (var ls = Files.lines(path)) {
            ls.forEach(line -> {
                lines.add(line);
            });
        } catch (Exception e) {
            e.printStackTrace();
        }

        System.out.println(solve_2(lines));
    }
}