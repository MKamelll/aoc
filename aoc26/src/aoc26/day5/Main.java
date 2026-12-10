package aoc26.day5;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashSet;
import java.util.List;

public class Main {
    public static StringBuilder apply_other(StringBuilder current_display, String instruction) {
        return apply_binary(current_display, instruction);
    }

    public static StringBuilder apply_binary(StringBuilder current_display, String instruction) {
        if (instruction.contains("->")) {
            var insts = instruction.split("->");
            var op1 = insts[0];
            var op2 = insts[insts.length - 1];
            for (int i = 0; i < current_display.length(); i++) {
                if (current_display.charAt(i) == op1.charAt(0)) {
                    current_display.setCharAt(i, op2.charAt(0));
                }
            }
            return current_display;
        }
        return apply_oct(current_display, instruction);
    }

    public static StringBuilder apply_oct(StringBuilder current_display, String instruction) {
        if (instruction.contains("oct")) {
            var val = Integer.parseInt(current_display.toString());
            return new StringBuilder(Integer.toOctalString(val));
        }
        return apply_bksp(current_display, instruction);
    }

    public static StringBuilder apply_bksp(StringBuilder current_display, String instruction) {
        if (instruction.contains("bksp")) {
            return current_display.deleteCharAt(Math.max(0, current_display.length() - 1));
        }
        return apply_nop(current_display, instruction);
    }

    public static StringBuilder apply_nop(StringBuilder current_display, String instruction) {
        if (instruction.contains("nop")) {
            return current_display;
        }
        return current_display;
    }

    public static Integer apply_program(Integer start, ArrayList<String> instructions) {
        var current_display = new StringBuilder(String.valueOf(start));
        for (var instruction : instructions) {
            if (current_display.isEmpty()) {
                current_display.append(0);
            }
            try {
                Integer.parseInt(instruction);
                if (current_display.toString().equals("0")) {
                    current_display.setCharAt(0, instruction.charAt(0));
                } else {
                    current_display.append(instruction.charAt(0));
                }
            } catch (Exception e) {
                var op = instruction.charAt(0);
                switch (op) {
                    case '*': {
                        var operand = Integer.parseInt(instruction.substring(1));
                        var curr_value = Integer.parseInt(current_display.toString());
                        var calc = curr_value * operand;
                        current_display = new StringBuilder(String.valueOf(calc));
                        break;
                    }
                    case '/': {
                        var operand = Integer.parseInt(instruction.substring(1));
                        var curr_value = Integer.parseInt(current_display.toString());
                        var calc = Math.floorDiv(curr_value, operand);
                        current_display = new StringBuilder(String.valueOf(calc));
                        break;
                    }
                    default: {
                        current_display = apply_other(current_display, instruction);
                        break;
                    }
                }
            }
        }
        if (current_display.isEmpty()) {
            current_display.append(0);
        }
        return Integer.parseInt(current_display.toString());
    }

    public static ArrayList<String> get_instructions(String line) {
        var program = new StringBuilder();
        var curr_inst = new StringBuilder();
        for (int i = 0; i < line.length(); i++) {
            if (line.charAt(i) == ']') {
                program.append(curr_inst);
                curr_inst = new StringBuilder();
                continue;
            } else if (line.charAt(i) == '[') {
                continue;
            }
            curr_inst.append(line.charAt(i));
        }
        return new ArrayList<>(Arrays.asList(program.toString().split(" ")));
    }

    public static Integer solve_1(ArrayList<String> lines) {
        var line = lines.get(0);
        line += " [nop]";
        var instructions = get_instructions(line);
        var results = new HashSet<Integer>();
        for (int i = 0; i < instructions.size(); i++) {
            for (int j = 0; j < instructions.size(); j++) {
                for (int k = 0; k < instructions.size(); k++) {
                    var perm = new ArrayList<>(List.of(instructions.get(i), instructions.get(j), instructions.get(k)));
                    var result = apply_program(0, perm);
                    results.add(result);
                }
            }
        }
        return results.stream().mapToInt(Integer::intValue).sum();
    }

    public static Integer solve_2(ArrayList<String> lines) {
        var line = lines.get(0);
        var instructions = get_instructions(line);
        var visited = new HashSet<Integer>();
        var queue = new ArrayDeque<Integer>();
        var maxDisplay = 9999;

        visited.add(0);
        queue.add(0);

        while (!queue.isEmpty()) {
            var curr = queue.poll();

            for (var instruction : instructions) {
                var next = apply_program(curr, new ArrayList<>(List.of(instruction)));
                if (next >= 0 && next <= maxDisplay && visited.add(next)) {
                    queue.add(next);
                }
            }
        }

        return visited.stream().mapToInt(Integer::intValue).sum();
    }

    public static void main(String[] args) {
        var path = Path.of("test.txt");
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
