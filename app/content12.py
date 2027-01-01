"""Gargey Codes: Java practice programs built from Izumi's own programs (v1.21):
StudentManagement (students in an ArrayList) and ProductCatalogue (array + ArrayList + HashMap).

Each task is a trimmed, non-interactive copy of the program (sample data instead of Scanner input) with one method
part left as @@. Same format as content9.T plus 'group' (the list header) and 'unit' (the Java unit it practises).
Checked and run (java Main.java) by verify9.py."""
from content9 import T


def G(group, unit, id, title, context, code, task, sol, checks, why, alts=(), wrong=()):
    t = T(id, title, context, code, task, sol, checks, why, alts, wrong, 'java')
    t['group'], t['unit'], t['run'] = group, unit, True
    return t


SG = 'Your program: Student Management'
PG = 'Your program: Product Catalogue'

STUDENT = '''import java.util.*;

public class Main {
    static class Student {
        private int id;
        private String name;
        private String branch;
        private double marks;
        Student(int id, String name, String branch, double marks) {
            this.id = id; this.name = name; this.branch = branch; this.marks = marks;
        }
        int getId() { return id; }
        String getName() { return name; }
        double getMarks() { return marks; }
        void setMarks(double marks) { this.marks = marks; }
        void display() { System.out.println(id + " | " + name + " | " + branch + " | " + marks); }
    }

    static ArrayList<Student> students = new ArrayList<>();

%s

    public static void main(String[] args) {
        students.add(new Student(1, "Izumi", "CSE", 88));
        students.add(new Student(2, "Raju", "IT", 72.5));
        students.add(new Student(3, "Priya", "CSE", 91));
%s
    }
}'''


def st(methods, main):
    return STUDENT % (methods, main)


PRODUCT = '''import java.util.*;

public class Main {
    static class Product {
        private int id;
        private String name;
        private double price;
        private int quantity;
        Product(int id, String name, double price, int quantity) {
            this.id = id; this.name = name; this.price = price; this.quantity = quantity;
        }
        int getId() { return id; }
        String getName() { return name; }
        double getPrice() { return price; }
        int getQuantity() { return quantity; }
        void setPrice(double price) { this.price = price; }
        void display() { System.out.printf("%%-5d %%-12s Rs.%%-9.2f %%d%%n", id, name, price, quantity); }
    }

    static Product[] fixedProducts = new Product[100];
    static int fixedCount = 0;
    static ArrayList<Product> products = new ArrayList<>();
    static HashMap<Integer, Product> productMap = new HashMap<>();

    static void load(Product p) {
        fixedProducts[fixedCount++] = p;
        products.add(p);
        productMap.put(p.getId(), p);
    }

%s

    public static void main(String[] args) {
        load(new Product(101, "Keyboard", 1200, 10));
        load(new Product(102, "Mouse", 600, 3));
        load(new Product(103, "Monitor", 12000, 8));
        load(new Product(104, "Headphones", 2500, 2));
%s
    }
}'''


def pr(methods, main):
    return PRODUCT % (methods, main)


TASKS = [
# ======================= Student Management =======================
G(SG, 'jv9', 'js_s1', 'Find a student by ID', 'Search, update and delete all start by finding the student with a given ID.',
  st('    static Student findStudent(int id) {\n        @@\n    }', '        findStudent(3).display();\n        System.out.println(findStudent(9));'),
  'Loop over students and return the one whose getId() equals id; return null if none matches.',
  'for (Student s : students) {\n    if (s.getId() == id) return s;\n}\nreturn null;',
  [(r'for\(student (\w+):students\)', 'Loop with for (Student s : students).'), (r'\.getid\(\)==id', 'Compare s.getId() == id.'), (r'return \w+;', 'Return the matching student.'), (r'return null;$', 'After the loop (not inside it), return null.')],
  'return inside the loop stops as soon as the student is found. null tells the caller "not found", which every menu option checks.',
  wrong=['for (Student s : students) {\n    if (s.getId() == id) return s;\n    return null;\n}']),
G(SG, 'jv3', 'js_s2', 'Class average', 'The principal wants the average marks of the class.',
  st('    static double average() {\n        if (students.isEmpty()) return 0;\n        @@\n    }', '        System.out.println("Average: " + average());'),
  'Add up every student\'s marks in total, then return total divided by the number of students.',
  'double total = 0;\nfor (Student s : students) total += s.getMarks();\nreturn total / students.size();',
  [(r'double total=0;', 'Start with double total = 0;'), (r'total\+=\w+\.getmarks\(\)', 'Add each student\'s getMarks() to total.'), (r'return total/students\.size\(\);', 'Return total / students.size().')],
  '(88 + 72.5 + 91) / 3 = 83.83… The isEmpty check above avoids dividing by zero.',
  wrong=['double total = 0;\nfor (Student s : students) total += s.getMarks();\nreturn total;']),
G(SG, 'jv3', 'js_s3', 'Find the class topper', 'Show the student with the highest marks.',
  st('    static Student topper() {\n        @@\n    }', '        topper().display();'),
  'Start with the first student as topper, replace it whenever a student has higher marks, and return topper.',
  'Student topper = students.get(0);\nfor (Student s : students) {\n    if (s.getMarks() > topper.getMarks()) topper = s;\n}\nreturn topper;',
  [(r'student topper=students\.get\(0\);', 'Start with Student topper = students.get(0);'), (r'\.getmarks\(\)>topper\.getmarks\(\)', 'Compare s.getMarks() > topper.getMarks().'), (r'topper=\w+;', 'Replace topper with the better student.'), (r'return topper;', 'Return topper.')],
  'The "running best" pattern: one pass, keep the best so far. Priya (91) wins.',
  alts=['Student topper = students.get(0);\nfor (Student s : students)\n    if (s.getMarks() > topper.getMarks())\n        topper = s;\nreturn topper;'],
  wrong=['Student topper = students.get(0);\nreturn topper;']),
G(SG, 'jv10', 'js_s4', 'Reject impossible marks', 'Someone typed 150 as marks. Refuse anything outside 0–100 with an exception.',
  st('    static void addStudent(Student st) {\n        @@\n        students.add(st);\n        System.out.println("Student added!");\n    }',
     '        try {\n            addStudent(new Student(4, "Pia", "ME", 150));\n        } catch (IllegalArgumentException e) {\n            System.out.println(e.getMessage());\n        }'),
  'If st\'s marks are below 0 or above 100, throw an IllegalArgumentException with the message "Marks must be between 0 and 100" (one line).',
  'if (st.getMarks() < 0 || st.getMarks() > 100) throw new IllegalArgumentException("Marks must be between 0 and 100");',
  [(r'^if\(', 'Start with an if.'), (r'getmarks\(\)<0', 'Check marks < 0.'), (r'\|\|', 'Join the two checks with || (either one is invalid).'), (r'getmarks\(\)>100', 'Check marks > 100.'), (r'throw new illegalargumentexception\("marks must be between 0 and 100"\)', 'throw new IllegalArgumentException("Marks must be between 0 and 100").')],
  'Throwing stops addStudent before the bad record is added; the caller\'s catch prints the message, as in your menu.',
  wrong=['if (st.getMarks() < 0 && st.getMarks() > 100) throw new IllegalArgumentException("Marks must be between 0 and 100");']),
G(SG, 'jv9', 'js_s5', 'No duplicate IDs', 'Two students got the same ID. addStudent must refuse an ID that already exists.',
  st('    static Student findStudent(int id) {\n        for (Student s : students) if (s.getId() == id) return s;\n        return null;\n    }\n    static void addStudent(Student st) {\n        @@\n        students.add(st);\n        System.out.println("Student added!");\n    }',
     '        addStudent(new Student(2, "Copy", "IT", 50));\n        addStudent(new Student(4, "Pia", "ME", 80));\n        System.out.println(students.size());'),
  'If findStudent(st.getId()) is not null, print "ID already exists!" and return.',
  'if (findStudent(st.getId()) != null) {\n    System.out.println("ID already exists!");\n    return;\n}',
  [(r'if\(findstudent\(st\.getid\(\)\)!=null\)', 'Check if (findStudent(st.getId()) != null).'), (r'system\.out\.println\("id already exists!"\);', 'Print "ID already exists!".'), (r'return;', 'return so the student is not added.')],
  'Reusing findStudent keeps one search routine. The copy is refused, Pia is added: 4 students.',
  wrong=['if (findStudent(st.getId()) != null) {\n    System.out.println("ID already exists!");\n}']),
G(SG, 'jv11', 'js_s6', 'Delete in one line', 'Your deleteStudent finds the student, then removes it. Collections can do both at once.',
  st('    static boolean deleteStudent(int id) {\n        @@\n    }', '        System.out.println(deleteStudent(2) + " " + deleteStudent(9) + " " + students.size());'),
  'Return the result of removing every student whose id equals id, using removeIf with a lambda.',
  'return students.removeIf(s -> s.getId() == id);',
  [(r'^return students\.removeif\(', 'return students.removeIf(...);'), (r'(\w+)->\1\.getid\(\)==id', 'Lambda: s -> s.getId() == id.')],
  'removeIf returns true if anything was removed: "true false 2".',
  wrong=['students.removeIf(s -> s.getId() == id);', 'return students.remove(id);']),
G(SG, 'jv11', 'js_s7', 'Rank list by marks', 'Print the students from highest to lowest marks.',
  st('    static void rank() {\n        @@\n        for (Student s : students) s.display();\n    }', '        rank();'),
  'Sort students by marks, highest first, using Comparator.comparingDouble and reversed().',
  'students.sort(Comparator.comparingDouble(Student::getMarks).reversed());',
  [(r'^students\.sort\(', 'Call students.sort(...).'), (r'comparator\.comparingdouble\(student::getmarks\)', 'Compare by Comparator.comparingDouble(Student::getMarks).'), (r'\.reversed\(\)', 'Add .reversed() for highest first.')],
  'comparingDouble builds the comparator from the getter; reversed() flips it: Priya, Izumi, Raju.',
  wrong=['students.sort(Comparator.comparingDouble(Student::getMarks));']),
# ======================= Product Catalogue =======================
G(PG, 'jv9', 'jp_p1', 'Refuse duplicate product IDs', 'Adding product 102 twice would corrupt the catalogue. The HashMap knows every ID.',
  pr('    static void addProduct(Product p) {\n        @@\n        load(p);\n        System.out.println("Product added!");\n    }',
     '        addProduct(new Product(102, "Copy", 1, 1));\n        addProduct(new Product(105, "Webcam", 3000, 6));\n        System.out.println(products.size());'),
  'If productMap already contains p\'s ID, print "Duplicate product ID!" and return.',
  'if (productMap.containsKey(p.getId())) {\n    System.out.println("Duplicate product ID!");\n    return;\n}',
  [(r'if\(productmap\.containskey\(p\.getid\(\)\)\)', 'Check if (productMap.containsKey(p.getId())).'), (r'system\.out\.println\("duplicate product id!"\);', 'Print "Duplicate product ID!".'), (r'return;', 'return before adding.')],
  'containsKey is O(1) on a HashMap, much faster than scanning the list. 5 products at the end.',
  wrong=['if (products.contains(p)) {\n    System.out.println("Duplicate product ID!");\n    return;\n}']),
G(PG, 'jv11', 'jp_p2', 'Search by name, any case', 'Typing "mo" should find both Mouse and Monitor.',
  pr('    static List<Product> searchByName(String keyword) {\n        @@\n    }', '        for (Product p : searchByName("MO")) p.display();'),
  'Return the products whose name contains keyword, ignoring case, using a stream with filter and toList().',
  'return products.stream().filter(p -> p.getName().toLowerCase().contains(keyword.toLowerCase())).toList();',
  [(r'^return products\.stream\(\)\.filter\(', 'return products.stream().filter(...)'), (r'getname\(\)\.tolowercase\(\)\.contains\(keyword\.tolowercase\(\)\)', 'Lowercase both sides: p.getName().toLowerCase().contains(keyword.toLowerCase()).'), (r'\.tolist\(\);?$', 'Collect with .toList().')],
  'Lowercasing both the name and the keyword makes "MO" match "Mouse" and "Monitor".',
  wrong=['return products.stream().filter(p -> p.getName().contains(keyword)).toList();']),
G(PG, 'jv10', 'jp_p3', 'Validate a price change', 'A price of 0 or a missing product must be refused.',
  pr('    static void updatePrice(int id, double newPrice) {\n        Product p = productMap.get(id);\n        @@\n        p.setPrice(newPrice);\n        System.out.println("Price updated!");\n    }',
     '        updatePrice(999, 50);\n        updatePrice(101, 0);\n        updatePrice(101, 1100);'),
  'If p is null or newPrice is not positive, print "Invalid product or price." and return.',
  'if (p == null || newPrice <= 0) {\n    System.out.println("Invalid product or price.");\n    return;\n}',
  [(r'p==null', 'Check p == null (unknown ID).'), (r'\|\|', 'Either problem is enough: ||.'), (r'newprice<=0', 'Check newPrice <= 0.'), (r'return;', 'return before updating.')],
  'Checking null first also prevents a NullPointerException on p.setPrice.',
  wrong=['if (newPrice <= 0) {\n    System.out.println("Invalid product or price.");\n    return;\n}']),
G(PG, 'jv11', 'jp_p4', 'Sort by price', 'Show the cheapest products first.',
  pr('    static void sortByPrice() {\n        @@\n        for (Product p : products) p.display();\n    }', '        sortByPrice();'),
  'Sort products by price, lowest first, with Comparator.comparingDouble.',
  'products.sort(Comparator.comparingDouble(Product::getPrice));',
  [(r'^products\.sort\(', 'Call products.sort(...).'), (r'comparator\.comparingdouble\(product::getprice\)|double\.compare\(\w+\.getprice\(\),\w+\.getprice\(\)\)', 'Compare by price: Comparator.comparingDouble(Product::getPrice).')],
  'Mouse 600, Keyboard 1200, Headphones 2500, Monitor 12000.',
  alts=['products.sort((a, b) -> Double.compare(a.getPrice(), b.getPrice()));'], wrong=['Collections.sort(products);']),
G(PG, 'jv3', 'jp_p5', 'Low-stock alert', 'Reorder anything with fewer than 5 units left.',
  pr('    static void lowStock() {\n        for (Product p : products) {\n            @@\n        }\n    }', '        lowStock();'),
  'Inside the loop, display p if its quantity is below 5 (one line).',
  'if (p.getQuantity() < 5) p.display();',
  [(r'^if\(p\.getquantity\(\)<5\)', 'if (p.getQuantity() < 5)'), (r'p\.display\(\);', 'then p.display();')],
  'Mouse (3) and Headphones (2) need reordering.',
  wrong=['if (p.getQuantity() <= 5) p.display();', 'p.display();']),
G(PG, 'jv3', 'jp_p6', 'Inventory value', 'Accounts needs the total stock value: price × quantity for every product.',
  pr('    static double inventoryValue() {\n        double total = 0;\n        for (Product p : products) {\n            @@\n        }\n        return total;\n    }', '        System.out.println("Total inventory value: Rs." + inventoryValue());'),
  'Add this product\'s price × quantity to total (one line).',
  'total += p.getPrice() * p.getQuantity();',
  [(r'^total\+=', 'Use total += ...'), (r'p\.getprice\(\)\*p\.getquantity\(\)|p\.getquantity\(\)\*p\.getprice\(\)', 'Multiply p.getPrice() by p.getQuantity().')],
  '12000 + 1800 + 96000 + 5000 = Rs.114800.0.',
  alts=['total += p.getQuantity() * p.getPrice();'], wrong=['total += p.getPrice();', 'total = p.getPrice() * p.getQuantity();']),
G(PG, 'jv4', 'jp_p7', 'Close the gap in the array', 'Deleting from the fixed array leaves a hole. Shift the later items left, like your deleteProduct.',
  pr('    static void deleteAt(int i) {\n        @@\n    }', '        deleteAt(1);\n        for (int i = 0; i < fixedCount; i++) System.out.print(fixedProducts[i].getName() + " ");\n        System.out.println("| count " + fixedCount + " | slot 3 " + fixedProducts[3]);'),
  'Shift every item after index i one place left, then clear the last used slot and decrease fixedCount (use --fixedCount).',
  'for (int j = i; j < fixedCount - 1; j++) fixedProducts[j] = fixedProducts[j + 1];\nfixedProducts[--fixedCount] = null;',
  [(r'for\(int j=i;j<fixedcount-1;j\+\+\)', 'Loop j from i to fixedCount - 2: for (int j = i; j < fixedCount - 1; j++).'), (r'fixedproducts\[j\]=fixedproducts\[j\+1\]', 'Shift left: fixedProducts[j] = fixedProducts[j + 1].'), (r'fixedproducts\[--fixedcount\]=null', 'Clear the old last slot: fixedProducts[--fixedCount] = null.')],
  'Arrays cannot shrink, so you shift and null the last slot. This O(n) shift is why ArrayList.remove is O(n) too.',
  wrong=['fixedProducts[i] = null;\nfixedCount--;']),
G(PG, 'jv11', 'jp_p8', 'Most expensive in one line', 'Your findMostExpensive loops by hand. The library can find the maximum for you.',
  pr('    static Product mostExpensive() {\n        @@\n    }', '        mostExpensive().display();'),
  'Return the product with the highest price using Collections.max and a price comparator.',
  'return Collections.max(products, Comparator.comparingDouble(Product::getPrice));',
  [(r'^return (collections\.max\(products,comparator\.comparingdouble\(product::getprice\)\)|products\.stream\(\)\.max\(comparator\.comparingdouble\(product::getprice\)\)\.get\(\))', 'return Collections.max(products, Comparator.comparingDouble(Product::getPrice));')],
  'Same O(n) single pass as your loop, in one readable line: Monitor.',
  alts=['return products.stream().max(Comparator.comparingDouble(Product::getPrice)).get();'], wrong=['return Collections.max(products);']),
]

# ======================= Prim's algorithm (minimum spanning tree) =======================
MG = "Your program: Prim's MST"
PRIM = '''import java.util.*;

public class Main {
    static class Edge {
        int destination, weight;
        Edge(int destination, int weight) { this.destination = destination; this.weight = weight; }
    }

    static class Node implements Comparable<Node> {
        int vertex, weight;
        Node(int vertex, int weight) { this.vertex = vertex; this.weight = weight; }
        @Override
        public int compareTo(Node other) {
            %s
        }
    }

    static void addEdge(List<List<Edge>> graph, int u, int v, int weight) {
        %s
    }

    static void prims(List<List<Edge>> graph, int source) {
        int V = graph.size();
        boolean[] visited = new boolean[V];
        PriorityQueue<Node> pq = new PriorityQueue<>();
        int totalWeight = 0, edgesUsed = 0;
        pq.offer(new Node(source, 0));
        System.out.println("Minimum Spanning Tree:");
        while (!pq.isEmpty()) {
            Node current = pq.poll();
            int u = current.vertex, weight = current.weight;
            %s
            visited[u] = true;
            totalWeight += weight;
            if (weight != 0) {
                System.out.println("Vertex: " + u + " Weight: " + weight);
                edgesUsed++;
            }
            for (Edge edge : graph.get(u)) {
                %s
            }
        }
        %s
        System.out.println("Total MST Weight: " + totalWeight);
    }

    public static void main(String[] args) {
        int V = %s;
        List<List<Edge>> graph = new ArrayList<>();
        for (int i = 0; i < V; i++) graph.add(new ArrayList<>());
        addEdge(graph, 0, 1, 2);
        addEdge(graph, 0, 3, 6);
        addEdge(graph, 1, 2, 3);
        addEdge(graph, 1, 3, 8);
        addEdge(graph, 1, 4, 5);
        addEdge(graph, 2, 4, 7);
        addEdge(graph, 3, 4, 9);
        prims(graph, 0);
    }
}'''
_DONE = ['return Integer.compare(this.weight, other.weight);',
         'graph.get(u).add(new Edge(v, weight));\n        graph.get(v).add(new Edge(u, weight));',
         'if (visited[u]) continue;',
         'if (!visited[edge.destination]) pq.offer(new Node(edge.destination, edge.weight));',
         'if (edgesUsed != V - 1) {\n            System.out.println("Graph is disconnected. No spanning tree exists.");\n            return;\n        }',
         '5']


def prim(slot, v='5'):
    parts = list(_DONE)
    parts[slot] = '@@'
    parts[5] = v
    return PRIM % tuple(parts)


TASKS += [
G(MG, 'jv8', 'jm_m1', 'Order nodes by weight', 'The PriorityQueue must hand out the cheapest edge first, so Node needs a natural order.',
  prim(0), 'Make compareTo order nodes by weight, smallest first, without risking integer overflow.',
  'return Integer.compare(this.weight, other.weight);',
  [(r'^return integer\.compare\(this\.weight,other\.weight\);?$', 'return Integer.compare(this.weight, other.weight);')],
  'Integer.compare avoids the overflow that this.weight - other.weight can hit with huge or negative values. Total MST weight: 16.',
  wrong=['return Integer.compare(other.weight, this.weight);', 'return this.weight > other.weight;']),
G(MG, 'jv9', 'jm_m2', 'Undirected edges', 'Roads between cities work both ways, so each edge must appear in both adjacency lists.',
  prim(1), 'Add the edge u–v with its weight to BOTH u\'s and v\'s lists (two lines).',
  'graph.get(u).add(new Edge(v, weight));\ngraph.get(v).add(new Edge(u, weight));',
  [(r'graph\.get\(u\)\.add\(new edge\(v,weight\)\);', 'u\'s list gets new Edge(v, weight).'), (r'graph\.get\(v\)\.add\(new edge\(u,weight\)\);', 'v\'s list gets new Edge(u, weight).')],
  'With only one direction, Prim would get stuck at vertices whose edges were stored on the other side.',
  wrong=['graph.get(u).add(new Edge(v, weight));']),
G(MG, 'jv3', 'jm_m3', 'Skip vertices already in the tree', 'The queue can hold the same vertex several times (reached by different edges). Only its first, cheapest pop counts.',
  prim(2), 'If u was already visited, skip to the next loop round (one line).',
  'if (visited[u]) continue;',
  [(r'^if\(visited\[u\]\)', 'if (visited[u])'), (r'continue;$', 'continue; (skip this stale entry)')],
  'Without this lazy-deletion check, a vertex would be added twice and the total would be wrong.',
  wrong=['if (visited[u]) break;', 'if (!visited[u]) continue;']),
G(MG, 'jv9', 'jm_m4', 'Offer the edges to new vertices', 'After adding u to the tree, every edge from u to an unvisited vertex becomes a candidate.',
  prim(3), 'Inside the loop over u\'s edges, offer a new Node(destination, weight) when the destination is not visited (one line).',
  'if (!visited[edge.destination]) pq.offer(new Node(edge.destination, edge.weight));',
  [(r'^if\(!visited\[edge\.destination\]\)', 'Only unvisited vertices: if (!visited[edge.destination]).'), (r'pq\.(offer|add)\(new node\(edge\.destination,edge\.weight\)\);', 'pq.offer(new Node(edge.destination, edge.weight));')],
  'The node carries the EDGE weight (not a distance from the source): that is the difference between Prim and Dijkstra.',
  alts=['if (!visited[edge.destination]) pq.add(new Node(edge.destination, edge.weight));'], wrong=['pq.offer(new Node(edge.destination, edge.weight));']),
G(MG, 'jv2', 'jm_m5', 'Detect a disconnected graph', 'Vertex 5 has no roads at all. A spanning tree needs exactly V − 1 edges, so this graph has none.',
  prim(4, '6'), 'After the loop: if edgesUsed is not V − 1, print "Graph is disconnected. No spanning tree exists." and return.',
  'if (edgesUsed != V - 1) {\n    System.out.println("Graph is disconnected. No spanning tree exists.");\n    return;\n}',
  [(r'if\(edgesused!=v-1\)', 'Check if (edgesUsed != V - 1).'), (r'system\.out\.println\("graph is disconnected\. ?no spanning tree exists\."\);', 'Print the disconnected message.'), (r'return;', 'return before printing a total.')],
  'A tree on V vertices always has V − 1 edges. Here vertex 5 is unreachable, so only 4 of the needed 5 edges exist.',
  wrong=['if (edgesUsed == V - 1) {\n    System.out.println("Graph is disconnected. No spanning tree exists.");\n    return;\n}']),
]
