
import java.util.*;

class Main {

    static class Edge {
        String node;
        int cost;

        Edge(String node, int cost) {
            this.node = node;
            this.cost = cost;
        }
    }

    static class State {
        String node;
        int g;
        int f;

        State(String node, int g, int h) {
            this.node = node;
            this.g = g;
            this.f = g + h;
        }
    }

    static Map<String, List<Edge>> graph = new HashMap<>();
    static Map<String, Integer> heuristic = new HashMap<>();

    static void addEdge(String u, String v, int cost) {
        graph.putIfAbsent(u, new ArrayList<>());
        graph.get(u).add(new Edge(v, cost));
    }

    static void aStar(String start, String goal) {

        PriorityQueue<State> open =
            new PriorityQueue<>(
                Comparator.comparingInt(s -> s.f)
            );

        Map<String, Integer> gScore = new HashMap<>();
        Map<String, String> parent = new HashMap<>();

        Set<String> closed = new HashSet<>();

        gScore.put(start, 0);

        open.add(new State(start, 0, heuristic.get(start)));

        while (!open.isEmpty()) {

            State current = open.poll();

            // Ignore outdated queue entries
            if (current.g != gScore.get(current.node)) {
                continue;
            }

            String u = current.node;

            if (u.equals(goal)) {

                List<String> path = new ArrayList<>();

                String temp = goal;

                while (temp != null) {
                    path.add(temp);
                    temp = parent.get(temp);
                }

                Collections.reverse(path);

                System.out.println("Shortest Path: " + path);
                System.out.println("Total Cost: " + current.g);

                return;
            }

            closed.add(u);

            for (Edge edge : graph.getOrDefault(
                    u, new ArrayList<>())) {

                String v = edge.node;

                int newCost = current.g + edge.cost;

                if (newCost < gScore.getOrDefault(
                        v, Integer.MAX_VALUE)) {

                    gScore.put(v, newCost);
                    parent.put(v, u);

                    closed.remove(v);

                    open.add(new State(
                        v,
                        newCost,
                        heuristic.get(v)
                    ));
                }
            }
        }

        System.out.println("Path not found!");
    }

    public static void main(String[] args) {

        addEdge("S", "A", 2);
        addEdge("S", "B", 5);

        addEdge("A", "C", 2);
        addEdge("A", "D", 5);

        addEdge("B", "D", 1);

        addEdge("C", "G", 3);
        addEdge("D", "G", 2);

        heuristic.put("S", 6);
        heuristic.put("A", 4);
        heuristic.put("B", 3);
        heuristic.put("C", 3);
        heuristic.put("D", 2);
        heuristic.put("G", 0);

        aStar("S", "G");
    }
}
