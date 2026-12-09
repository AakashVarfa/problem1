import java.util.*;

class Main {

    static class Node {
        int value;
        List<Node> children;

        Node(int value) {
            this.value = value;
            children = new ArrayList<>();
        }

        void addChild(Node node) {
            children.add(node);
        }
    }

    static int minimax(Node node, boolean isMax) {

        if (node.children.isEmpty()) {
            return node.value;
        }

        if (isMax) {

            int best = Integer.MIN_VALUE;

            for (Node child : node.children) {
                int val = minimax(child, false);
                best = Math.max(best, val);
            }

            return best;
        } 
        else {

            int best = Integer.MAX_VALUE;

            for (Node child : node.children) {
                int val = minimax(child, true);
                best = Math.min(best, val);
            }

            return best;
        }
    }

    public static void main(String[] args) {

        Node root = new Node(0);

        Node left = new Node(0);
        Node right = new Node(0);

        left.addChild(new Node(3));
        left.addChild(new Node(5));

        right.addChild(new Node(2));
        right.addChild(new Node(9));

        root.addChild(left);
        root.addChild(right);

        int ans = minimax(root, true);

        System.out.println("Best value: " + ans);
    }
}