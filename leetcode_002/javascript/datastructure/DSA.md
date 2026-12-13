# Data Structures and Types

## 1. What are Data Structures?

A **Data Structure** is a way of storing and organizing data in a computer so that it can be accessed, managed, and updated efficiently.

Choosing the right data structure depends on the requirements of a project.

**Example:**
If we want to store data sequentially in memory, we can use an Array data structure.

### Difference Between Data Structure and Data Type

- **Data Type:** Defines the type of data that can be stored, such as int, float, char, and string.
- **Data Structure:** Organizes and stores data in a specific way for efficient access and modification.

---

## 2. Types of Data Structures

Data structures are mainly divided into two categories:

1. Linear Data Structure
2. Non-Linear Data Structure

---

# 3. Linear Data Structures

A **Linear Data Structure** is a type of data structure in which elements are arranged sequentially, one after another.

Each element is connected to its previous and next element (except the first and last elements).

### Characteristics

- Elements are arranged in a sequence.
- Data is organized in a particular order.
- Easy to implement and understand.
- Elements can be traversed sequentially.

### Types of Linear Data Structures

### 3.1 Array

An **Array** is a data structure in which elements are stored in continuous (contiguous) memory locations.

All elements of an array are of the same data type.

**Example:**

```python
numbers = [10, 20, 30, 40, 50]
```

**Explanation:**

- 10 is stored at index 0.
- 20 is stored at index 1.
- 30 is stored at index 2.
- 40 is stored at index 3.
- 50 is stored at index 4.

**Key Point:** Array elements are accessed using indexes.

### 3.2 Stack

A **Stack** is a linear data structure that follows the LIFO principle.

LIFO stands for **Last In, First Out**.

The last element inserted into the stack is the first element removed.

**Real-Life Example:**

A pile of plates:
- The last plate placed on top is removed first.

**Main Operations:**

- Push: Adds an element to the stack.
- Pop: Removes the top element.
- Peek: Displays the top element.

**Key Point:** In a stack, insertion and deletion happen from the same end called TOP.

### 3.3 Queue

A **Queue** is a linear data structure that follows the FIFO principle.

FIFO stands for **First In, First Out**.

The first element inserted into the queue is the first element removed.

**Real-Life Example:**

People standing in a ticket counter queue:
- The person who comes first gets the ticket first.

**Main Operations:**

- Enqueue: Adds an element to the queue.
- Dequeue: Removes an element from the queue.
- Front: Accesses the first element.

**Key Point:** In a queue, insertion and deletion happen at separate ends.

### 3.4 Linked List

A **Linked List** is a linear data structure in which data elements are connected through a series of nodes.

Each node contains:
1. Data: Stores the actual value.
2. Pointer/Address: Stores the address of the next node.

**Example:**

```text
10 → 20 → 30 → 40 → NULL
```

**Explanation:**

- Each node stores data.
- Each node points to the next node.
- The last node points to NULL.

**Key Point:** Linked list elements are connected using pointers or references.

---

# 4. Non-Linear Data Structures

A **Non-Linear Data Structure** is a type of data structure in which elements are not arranged sequentially.

Instead, elements are organized in a hierarchical or interconnected manner.

### Characteristics

- Elements are not arranged in a single sequence.
- Data can be organized at different levels.
- One element can be connected to multiple elements.
- Examples include Trees and Graphs.

### Types of Non-Linear Data Structures

### 4.1 Graph

A **Graph** is a non-linear data structure consisting of vertices and edges.

- Vertex: Represents a node.
- Edge: Represents the connection between two vertices.

**Example:**

A social network:
- Each person represents a vertex.
- The friendship between two people represents an edge.

**Popular Graph-Based Data Structures and Concepts:**

1. Spanning Tree
2. Minimum Spanning Tree
3. Strongly Connected Components
4. Adjacency Matrix
5. Adjacency List

### 4.2 Tree

A **Tree** is a non-linear data structure consisting of nodes connected through edges.

It represents data in a hierarchical structure.

In a tree, there is only one path between any two connected nodes.

**Example:**

```text
          A
         / \
        B   C
       / \
      D   E
```

**Explanation:**

- A is the Root Node.
- B and C are Child Nodes of A.
- D and E are Child Nodes of B.
- Nodes without children are called Leaf Nodes.

**Popular Tree-Based Data Structures:**

1. Binary Tree
2. Binary Search Tree (BST)
3. AVL Tree
4. B-Tree
5. B+ Tree
6. Red-Black Tree

---

# 5. Linear vs Non-Linear Data Structures

| Linear Data Structure | Non-Linear Data Structure |
|---|---|
| Elements are arranged sequentially. | Elements are arranged in hierarchical or interconnected ways. |
| Elements are present on a single level. | Elements can be present at different levels. |
| Traversal is generally sequential. | Traversal can follow different paths. |
| Memory organization depends on the structure used. | Memory organization depends on the structure used. |
| Time complexity depends on the operation and data size. | Time complexity depends on the operation and data size. |
| Examples: Array, Stack, Queue, Linked List. | Examples: Tree and Graph. |

---

# 6. Summary

Data structures help organize and manage data efficiently.

There are two main types:

**1. Linear Data Structures**
- Array
- Stack
- Queue
- Linked List

**2. Non-Linear Data Structures**
- Graph
- Tree

Choosing the correct data structure helps improve the efficiency of a program and makes data management easier.

---

## Conclusion

Data Structures are an important part of Data Structures and Algorithms (DSA). Understanding their types and operations helps us write efficient programs and solve complex programming problems.