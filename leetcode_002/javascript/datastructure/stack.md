# Stack Data Structure

## 1. What is a Stack?

A **Stack** is a linear data structure that follows the **LIFO (Last In, First Out)** principle.

This means the last element inserted into the stack is the first element removed.

### Real-Life Example

A stack works just like a pile of plates placed on top of each other.

- We add a new plate on the top.
- We remove the plate from the top.
- To access a plate at the bottom, we must first remove all the plates above it.

This is exactly how the Stack Data Structure works.

---

## 2. LIFO Principle of Stack

LIFO stands for **Last In, First Out**.

In a stack, elements are added and removed from the same end, called the **TOP**.

### Stack Operations

- **Push:** Adding an element to the top of the stack.
- **Pop:** Removing an element from the top of the stack.

### Example

Consider inserting three elements: 10, 20, and 30.

**Step 1: Push 10**

```text
| 10 | ← TOP
```

**Step 2: Push 20**

```text
| 20 | ← TOP
| 10 |
```

**Step 3: Push 30**

```text
| 30 | ← TOP
| 20 |
| 10 |
```

**Step 4: Pop**

The element 30 is removed first because it was inserted last.

```text
| 20 | ← TOP
| 10 |
```

**Explanation:**

Although 30 was inserted last, it was removed first. This demonstrates the LIFO principle.

---

## 3. Basic Operations of Stack

There are five basic operations that allow us to perform different actions on a stack.

### 3.1 Push

**Definition:** Push is the operation used to add a new element to the top of a stack.

**Example:**

```text
Before Push:

| 20 | ← TOP
| 10 |

Push(30)

After Push:

| 30 | ← TOP
| 20 |
| 10 |
```

### 3.2 Pop

**Definition:** Pop is the operation used to remove the top element from a stack.

**Example:**

```text
Before Pop:

| 30 | ← TOP
| 20 |
| 10 |

After Pop:

| 20 | ← TOP
| 10 |
```

The element 30 is removed.

### 3.3 IsEmpty

**Definition:** IsEmpty is used to check whether the stack contains any elements.

- Returns True if the stack is empty.
- Returns False if the stack contains elements.

**Example:**

```python
stack = []

print(len(stack) == 0)
```

**Output:**

```text
True
```

### 3.4 IsFull

**Definition:** IsFull is used to check whether the stack has reached its maximum capacity.

It is mainly applicable to fixed-size stack implementations.

**Example:**

If the maximum capacity is 3 and the stack contains 3 elements, the stack is full.

```text
| 30 |
| 20 |
| 10 |
```

### 3.5 Peek

**Definition:** Peek is used to view or get the top element of a stack without removing it.

**Example:**

```text
Stack:

| 30 | ← TOP
| 20 |
| 10 |

Peek = 30
```

The element 30 is displayed but remains in the stack.

---

## 4. Summary of Stack Operations

| Operation | Description |
|---|---|
| Push | Adds an element to the top. |
| Pop | Removes the top element. |
| IsEmpty | Checks whether the stack is empty. |
| IsFull | Checks whether the stack is full. |
| Peek | Returns the top element without removing it. |

---

## 5. Important Points to Remember

1. Stack is a linear data structure.
2. Stack follows the LIFO principle.
3. LIFO means Last In, First Out.
4. Push is used to insert an element.
5. Pop is used to remove an element.
6. Peek displays the top element without removing it.
7. Insertion and deletion happen from the same end called TOP.

---

## Conclusion

A Stack is an important linear data structure that follows the LIFO principle. It allows insertion and deletion of elements from the top using operations such as Push and Pop.

Understanding stack operations helps in learning more advanced Data Structures and Algorithms (DSA) concepts.

## 6. Working of Stack Data Structure

A Stack uses a pointer called **TOP** to keep track of the topmost element. The TOP pointer helps perform insertion and deletion operations.

### Steps Involved in Working of Stack

**1. TOP Pointer**

A pointer called TOP is used to keep track of the top element in the stack.

**2. Stack Initialization**

When initializing an empty stack, TOP is assigned the value `-1`.

```python
TOP = -1
```

This indicates that the stack is empty.

We can check whether the stack is empty using:

```python
TOP == -1
```

**3. Push Operation (Insertion)**

When inserting an element into the stack:

- First, check whether the stack is full.
- Increase the TOP value by 1.
- Insert the new element at the position indicated by TOP.

```python
TOP = TOP + 1
```

**4. Pop Operation (Deletion)**

When removing an element from the stack:

- First, check whether the stack is empty.
- Access the element pointed to by TOP.
- Decrease the TOP value by 1.

```python
TOP = TOP - 1
```

**5. Stack Overflow**

Before performing the Push operation, check whether the stack is already full.

If we try to insert an element into a full stack, it results in **Stack Overflow**.

**6. Stack Underflow**

Before performing the Pop operation, check whether the stack is empty.

If we try to remove an element from an empty stack, it results in **Stack Underflow**.

### Example: Working of TOP Pointer

Consider a stack with three elements: 10, 20, and 30.

**Initially:**

```text
TOP = -1
Stack is empty.
```

**After Push(10):**

```text
| 10 |  ← TOP = 0
```

**After Push(20):**

```text
| 20 |  ← TOP = 1
| 10 |
```

**After Push(30):**

```text
| 30 |  ← TOP = 2
| 20 |
| 10 |
```

**After Pop():**

The element 30 is removed.

```text
| 20 |  ← TOP = 1
| 10 |
```

### Summary

| Operation | Working |
|---|---|
| Initialization | Set TOP = -1 |
| Push | Increment TOP and insert an element |
| Pop | Remove the top element and decrement TOP |
| Stack Overflow | Trying to insert into a full stack |
| Stack Underflow | Trying to remove from an empty stack |

**Important Points:**
- TOP = -1 means the stack is empty.
- TOP points to the topmost element.
- Push increases TOP.
- Pop decreases TOP.
- Always check whether the stack is full before Push and empty before Pop.

### Conclusion

The TOP pointer plays an important role in stack operations. It helps identify the topmost element and manages insertion and deletion efficiently.