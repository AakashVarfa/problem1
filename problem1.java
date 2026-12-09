
import java.util.*;

class Main {

    static class State {
        int a, b, c;
        State(int a, int b, int c) {
            this.a = a;
            this.b = b;
            this.c = c;
        }
    }

    static String key(State s) {
        return s.a + "," + s.b + "," + s.c;
    }

    static void bfs() {

        Queue<State> q = new LinkedList<>();
        Map<String, String> parent = new HashMap<>();

        State start = new State(8, 0, 0);

        q.add(start);
        parent.put(key(start), null);

        while (!q.isEmpty()) {

            State s = q.poll();

            if (s.a == 4 && s.b == 4 && s.c == 0) {

                List<String> path = new ArrayList<>();
                String k = key(s);

                while (k != null) {
                    path.add(k);
                    k = parent.get(k);
                }

                Collections.reverse(path);

                for (String step : path) {
                    System.out.println(step);
                }
                return;
            }

            int[] water = {s.a, s.b, s.c};
            int[] capacity = {8, 5, 3};

            for (int i = 0; i < 3; i++) {
                for (int j = 0; j < 3; j++) {

                    if (i == j) continue;

                    int[] next = water.clone();

                    int amount = Math.min(
                        water[i],
                        capacity[j] - water[j]
                    );

                    next[i] -= amount;
                    next[j] += amount;

                    State ns = new State(
                        next[0], next[1], next[2]
                    );

                    String nk = key(ns);

                    if (!parent.containsKey(nk)) {
                        parent.put(nk, key(s));
                        q.add(ns);
                    }
                }
            }
        }
    }

    public static void main(String[] args) {
        bfs();
    }
}
