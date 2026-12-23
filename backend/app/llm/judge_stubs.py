"""Compile-only declarations for judge-provided types, selected by catalog slug.

These model signatures for type checking. They never implement a judge or run.
"""

_JAVA = {
    "first-bad-version": "class VersionControl { public native boolean isBadVersion(int v); }",
    "guess-number-higher-or-lower": "class GuessGame { public native int guess(int n); }",
    "implement-rand10-using-rand7": "class SolBase { public native int rand7(); }",
    "find-in-mountain-array": "interface MountainArray { int get(int i); int length(); }",
    "guess-the-word": "interface Master { int guess(String word); }",
    "find-positive-integer-solution-for-a-given-equation": "interface CustomFunction { int f(int x, int y); }",
    "clone-graph": """class Node { public int val; public List<Node> neighbors;
        public Node() {} public Node(int v) {} public Node(int v, ArrayList<Node> n) {} }""",
    "construct-quad-tree": """class Node { public boolean val, isLeaf;
        public Node topLeft, topRight, bottomLeft, bottomRight;
        public Node() {} public Node(boolean v, boolean leaf) {}
        public Node(boolean v, boolean leaf, Node a, Node b, Node c, Node d) {} }""",
    "copy-list-with-random-pointer": "class Node { int val; Node next, random; Node(int v) {} }",
    "flatten-a-multilevel-doubly-linked-list": "class Node { public int val; public Node prev, next, child; }",
    "n-ary-tree-preorder-traversal": """class Node { public int val; public List<Node> children;
        public Node() {} public Node(int v) {} public Node(int v, List<Node> c) {} }""",
    "populating-next-right-pointers-in-each-node": """class Node {
        public int val; public Node left, right, next; public Node() {} public Node(int v) {}
        public Node(int v, Node l, Node r, Node n) {} }""",
    "flatten-nested-list-iterator": """interface NestedInteger {
        boolean isInteger(); Integer getInteger(); List<NestedInteger> getList(); }""",
    "mini-parser": """class NestedInteger {
        public NestedInteger() {} public NestedInteger(int v) {}
        public native boolean isInteger(); public native Integer getInteger();
        public native void setInteger(int v); public native void add(NestedInteger n);
        public native List<NestedInteger> getList(); }""",
}

_CPP = {
    "first-bad-version": "bool isBadVersion(int);",
    "guess-number-higher-or-lower": "struct GuessGame { int guess(int); };",
    "implement-rand10-using-rand7": "int rand7();",
    "find-in-mountain-array": "struct MountainArray { int get(int); int length(); };",
    "guess-the-word": "struct Master { int guess(string); };",
    "find-positive-integer-solution-for-a-given-equation": "struct CustomFunction { int f(int, int); };",
    "clone-graph": """struct Node { int val; vector<Node*> neighbors;
        Node(); Node(int); Node(int, vector<Node*>); };""",
    "construct-quad-tree": """struct Node { bool val, isLeaf;
        Node *topLeft, *topRight, *bottomLeft, *bottomRight;
        Node(); Node(bool, bool); Node(bool, bool, Node*, Node*, Node*, Node*); };""",
    "copy-list-with-random-pointer": "struct Node { int val; Node *next, *random; Node(int); };",
    "flatten-a-multilevel-doubly-linked-list": "struct Node { int val; Node *prev, *next, *child; };",
    "n-ary-tree-preorder-traversal": """struct Node { int val; vector<Node*> children;
        Node(); Node(int); Node(int, vector<Node*>); };""",
    "populating-next-right-pointers-in-each-node": """struct Node { int val; Node *left, *right, *next;
        Node(); Node(int); Node(int, Node*, Node*, Node*); };""",
    "peeking-iterator": """struct Iterator {
        Iterator(const vector<int>&); Iterator(const Iterator&); int next(); bool hasNext() const; };""",
    "flatten-nested-list-iterator": """struct NestedInteger {
        bool isInteger() const; int getInteger() const; const vector<NestedInteger>& getList() const; };""",
    "mini-parser": """struct NestedInteger {
        NestedInteger(); NestedInteger(int); bool isInteger() const; int getInteger() const;
        void setInteger(int); void add(const NestedInteger&); const vector<NestedInteger>& getList() const; };""",
}

_ALIASES = {
    "n-ary-tree-level-order-traversal": "n-ary-tree-preorder-traversal",
    "populating-next-right-pointers-in-each-node-ii": "populating-next-right-pointers-in-each-node",
}


def judge_stub(slug: str, language: str) -> str:
    stubs = _JAVA if language == "java" else _CPP
    return stubs.get(_ALIASES.get(slug, slug), "")
