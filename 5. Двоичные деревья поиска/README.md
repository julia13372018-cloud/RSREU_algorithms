# Тема 5. Двоичные деревья поиска

## Задача №3557. Бинарное дерево (вставка, поиск, удаление)

Напишите программу, которая будет реализовывать действия в бинарном дереве поиска «вставить», «удалить» и «найти» (по значению). Программа должна обрабатывать запросы четырёх видов:

- `ADD n` — если указанного числа еще нет в дереве, вставлять его и выводить слово «DONE», если уже есть — оставлять дерево как было и выводить слово «ALREADY».
- `DELETE n` — если указанное число есть в дереве, удалять его и выводить слово «DONE», если нет — оставлять дерево как было и выводить слово «CANNOT». При удалении элемента, имеющего два сына, обязательно обменивать значение с максимальным элементом левого поддерева.
- `SEARCH n` — следует выводить слово «YES» (если значение найдено в дереве) или слово «NO» (если не найдено). Дерево при этом не меняется.
- `PRINTTREE` — выводить все дерево, обязательно используя алгоритм, указанный в формате вывода результатов.

**Входные данные**

В каждой строке входных данных записан один из запросов `ADD n` или `DELETE n` или `SEARCH n` или `PRINTTREE`. Гарантируется, что запросы `PRINTTREE` будут вызываться только в моменты, когда дерево не пустое. Общее количество запросов не превышает $1000$, из них не более $20$ запросов `PRINTTREE`.

**Выходные данные**

Для каждого запроса выводите ответ на него. Для запросов `ADD`, `DELETE` и `SEARCH` — соответствующее слово в отдельной строке. На запрос `PRINTTREE` надо выводить дерево, обязательно согласно такому алгоритму:

```
template<class T> void print_tree (Node<T> *p, int level)
{
    if (p==NULL)
        return;
    print_tree (p->left, level+1);
    for(int i=0; i<level; i++)
        cout << ".";
    cout << p->data << endl;
    print_tree (p->right, level+1);
}
```

(Изначальный вызов этой функции `print_tree(root,0)`.)

```
import sys

# Узел бинарного дерева поиска: хранит ключ и ссылки на левого и правого потомков
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# Вставка ключа в дерево поиска с выводом статуса операции
def insert(root, key):
    if root is None:
        print("DONE")
        return Node(key)
    if key == root.key:
        print("ALREADY")
        return root
    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root

# Поиск ключа по свойству двоичного дерева поиска (дерево не меняется)
def search(root, key):
    if root is None:
        return False
    if root.key == key:
        return True
    if key < root.key:
        return search(root.left, key)
    return search(root.right, key)

# Удаление узла по значению ключа
def delete(root, key):
    if root is None:
        print("CANNOT")
        return None
    if key < root.key:
        root.left = delete(root.left, key)
    elif key > root.key:
        root.right = delete(root.right, key)
    else:
        print("DONE")
        if root.left is None: return root.right
        if root.right is None: return root.left
    return root

# Вывод дерева с отступами из точек в соответствии с глубиной уровня
def print_tree(root, level=0):
    if root is None:
        return
    print_tree(root.left, level + 1)
    print("." * level + str(root.key))
    print_tree(root.right, level + 1)

if __name__ == "__main__":
    lines = sys.stdin.read().splitlines()
    root = None
    # Последовательно обрабатываем команды из стандартного ввода
    for line in lines:
        if not line: continue
        parts = line.split()
        cmd = parts[0]
        if cmd == "ADD":
            root = insert(root, int(parts[1]))
        elif cmd == "SEARCH":
            print("YES" if search(root, int(parts[1])) else "NO")
```

[файл](./3557.%20Бинарное%20дерево%20(вставка,%20поиск,%20удаление).py)

---

## Задача №757. Количество уровней дерева

Реализуйте бинарное дерево поиска для целых чисел. Программа получает на вход последовательность целых чисел и строит из них дерево.
Элементы в деревья добавляются в соответствии с результатом поиска их места. Если элемент уже существует в дереве, добавлять его не надо.
Балансировка дерева не производится.

**Входные данные**

На вход программа получает последовательность натуральных чисел. Последовательность завершается числом $0$, которое означает конец ввода, и добавлять его в дерево не надо.

**Выходные данные**

Выведите единственное число — количество уровней получившегося дерева.

```
import sys
sys.setrecursionlimit(2000)

# Узел бинарного дерева поиска
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# Вставка уникального ключа в дерево поиска
def insert(root, key):
    if root is None: return Node(key)
    if key < root.key: root.left = insert(root.left, key)
    elif key > root.key: root.right = insert(root.right, key)
    return root

# Подсчёт количества уровней (высоты) бинарного дерева
def get_height(root):
    if root is None: return 0
    return max(get_height(root.left), get_height(root.right)) + 1

if __name__ == "__main__":
    nums = [int(x) for x in sys.stdin.read().split()]
    root = None
    # Считываем элементы до завершающего нуля и строим дерево
    for x in nums:
        if x == 0: break
        root = insert(root, x)
    print(get_height(root))
```

[файл](./757.%20Количество%20уровней%20дерева.py)

---

## Задача №758. Количество элементов

Подсчитайте количество элементов в получившемся дереве и выведите это количество.

**Входные данные**

Вводится последовательность целых чисел, оканчивающаяся нулем. Сам ноль в последовательность не входит.

**Выходные данные**

Выведите ответ на задачу.

```
import sys

# Узел бинарного дерева поиска
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# Вставка элемента в дерево без дублирования ключей
def insert(root, key):
    if root is None: return Node(key)
    if key < root.key: root.left = insert(root.left, key)
    elif key > root.key: root.right = insert(root.right, key)
    return root

# Подсчёт общего числа узлов в дереве
def count_nodes(root):
    if root is None: return 0
    return count_nodes(root.left) + count_nodes(root.right) + 1

if __name__ == "__main__":
    nums = [int(x) for x in sys.stdin.read().split()]
    root = None
    for x in nums:
        if x == 0: break
        root = insert(root, x)
    print(count_nodes(root))
```

[файл](./758.%20Количество%20элементов.py)

---

## Задача №759. Второй максимум

Выведите второй по величине элемент в построенном дереве. Гарантируется, что такой найдется.

**Входные данные**

Дана последовательность целых чисел, оканчивающаяся нулем. Сам ноль в последовательность не входит.

**Выходные данные**

Выведите ответ на задачу.

```
import sys

# Узел бинарного дерева поиска
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# Вставка ключа в дерево поиска
def insert(root, key):
    if root is None: return Node(key)
    if key < root.key: root.left = insert(root.left, key)
    elif key > root.key: root.right = insert(root.right, key)
    return root

# Поиск второго по величине элемента в бинарном дереве поиска
def find_second_max(root):
    curr = root
    parent = None
    # Спускаемся в самый правый узел (максимальный элемент), запоминая родителя
    while curr.right is not None:
        parent = curr
        curr = curr.right
    # Если у максимума есть левое поддерево, второй максимум — наибольший элемент в нём
    if curr.left is not None:
        curr = curr.left
        while curr.right is not None:
            curr = curr.right
        return curr.key
    # Иначе второй максимум — родитель максимального узла
    return parent.key

if __name__ == "__main__":
    nums = [int(x) for x in sys.stdin.read().split()]
    root = None
    for x in nums:
        if x == 0: break
        root = insert(root, x)
    print(find_second_max(root))
```

[файл](./759.%20Второй%20максимум.py)

---

## Задача №760. Обход

Выведите все элементы полученного дерева в порядке возрастания.

**Входные данные**

Вводится последовательность целых чисел, оканчивающаяся нулем. Сам ноль в последовательность не входит. По данной последовательности требуется построить дерево.

**Выходные данные**

Выведите ответ на задачу.

```
import sys

# Узел бинарного дерева поиска
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# Вставка ключа в дерево поиска
def insert(root, key):
    if root is None: return Node(key)
    if key < root.key: root.left = insert(root.left, key)
    elif key > root.key: root.right = insert(root.right, key)
    return root

# Симметричный (in-order) обход выводит элементы BST в порядке возрастания
def inorder_print(root):
    if root:
        inorder_print(root.left)
        print(root.key)
        inorder_print(root.right)

if __name__ == "__main__":
    nums = [int(x) for x in sys.stdin.read().split()]
    root = None
    for x in nums:
        if x == 0: break
        root = insert(root, x)
    inorder_print(root)
```

[файл](./760.%20Обход.py)

---

## Задача №761. Вывод листьев

Для полученного дерева выведите список всех листьев (вершин, не имеющих потомков) в порядке возрастания.

**Входные данные**

Вводится последовательность целых чисел, оканчивающаяся нулем. Сам ноль в последовательность не входит.

**Выходные данные**

Выведите ответ на задачу.

```
import sys

# Узел бинарного дерева поиска
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# Вставка ключа в дерево поиска
def insert(root, key):
    if root is None: return Node(key)
    if key < root.key: root.left = insert(root.left, key)
    elif key > root.key: root.right = insert(root.right, key)
    return root

# Обход слева направо с выводом узлов, не имеющих потомков (листьев)
def print_leaves(root):
    if root is None: return
    if root.left is None and root.right is None:
        print(root.key)
        return
    print_leaves(root.left)
    print_leaves(root.right)

if __name__ == "__main__":
    nums = [int(x) for x in sys.stdin.read().split()]
    root = None
    for x in nums:
        if x == 0: break
        root = insert(root, x)
    print_leaves(root)
```

[файл](./761.%20Вывод%20листьев.py)

---

## Задача №762. Вывод развилок

Для полученного дерева выведите список всех вершин, имеющих по два ребёнка, в порядке возрастания.

**Входные данные**

Вводится последовательность целых чисел, оканчивающаяся нулем. Сам ноль в последовательность не входит. Постройте по этой последовательности дерево.

**Выходные данные**

Выведите ответ задачи.

```
import sys

# Узел бинарного дерева поиска
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# Вставка ключа в дерево поиска
def insert(root, key):
    if root is None: return Node(key)
    if key < root.key: root.left = insert(root.left, key)
    elif key > root.key: root.right = insert(root.right, key)
    return root

# Вывод в порядке возрастания вершин, у которых есть и левый, и правый потомки
def print_forks(root):
    if root is None: return
    print_forks(root.left)
    if root.left is not None and root.right is not None:
        print(root.key)
    print_forks(root.right)

if __name__ == "__main__":
    nums = [int(x) for x in sys.stdin.read().split()]
    root = None
    for x in nums:
        if x == 0: break
        root = insert(root, x)
    print_forks(root)
```

[файл](./762.%20Вывод%20развилок.py)

---

## Задача №763. Вывод веток

Для полученного дерева выведите список всех вершин, имеющих только одного ребёнка, в порядке возрастания.

**Входные данные**

Вводится последовательность целых чисел, оканчивающаяся нулем. Построить по ней дерево.

**Выходные данные**

Выведите список требуемых вершин.

```
import sys

# Узел бинарного дерева поиска
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# Вставка ключа в дерево поиска
def insert(root, key):
    if root is None: return Node(key)
    if key < root.key: root.left = insert(root.left, key)
    elif key > root.key: root.right = insert(root.right, key)
    return root

# Вывод в порядке возрастания вершин, имеющих ровно одного потомка
def print_branches(root):
    if root is None: return
    print_branches(root.left)
    if (root.left is None) != (root.right is None):
        print(root.key)
    print_branches(root.right)

if __name__ == "__main__":
    nums = [int(x) for x in sys.stdin.read().split()]
    root = None
    for x in nums:
        if x == 0: break
        root = insert(root, x)
    print_branches(root)
```

[файл](./763.%20Вывод%20веток.py)

---

## Задача №764. Сбалансированность

Дерево называется сбалансированным, если для любой его вершины высота левого и правого поддерева для этой вершины различаются не более чем на $1$.

**Входные данные**

Вводится последовательность целых чисел, оканчивающаяся нулем. Сам ноль в последовательность не входит. Постройте дерево, соответствующее данной последовательности.

**Выходные данные**

Определите, является ли дерево сбалансированным, выведите слово `YES` или `NO`.

```
class Node:
    def __init__(self, k):
        self.k = k
        self.l = None
        self.r = None


class derevo:
    def __init__(self):
        self.root = None
        self.z = []
        self.flag = "YES"

    # Вставка ключа в дерево поиска
    def add(self, k):
        self.aflag = "DONE"
        self.root = self._add(self.root, k)
        return self.aflag

    def _add(self, node, k):
        if node is None:
            return Node(k)

        if k == node.k:
            self.aflag = "ALREADY"
        elif k < node.k:
            node.l = self._add(node.l, k)
        else:
            node.r = self._add(node.r, k)
        return node

    def search(self, k):
        return self._search(self.root, k)

    def _search(self, node, k):
        if node is None:
            return "NO"
        if k == node.k:
            return "YES"
        elif k < node.k:
            return self._search(node.l, k)
        else:
            return self._search(node.r, k)

    def delete(self, k):
        self.dflag = False
        self.root = self._delete(self.root, k)
        if self.dflag:
            return "DONE"
        else:
            return "CANNOT"

    def _delete(self, node, k):
        if node is None:
            return None

        if k < node.k:
            node.l = self._delete(node.l, k)
        elif k > node.k:
            node.r = self._delete(node.r, k)
        else:
            self.dflag = True

            if node.l is None:
                return node.r
            elif node.r is None:
                return node.l

            mxl = node.l
            while mxl.r is not None:
                mxl = mxl.r

            node.k = mxl.k
            node.l = self._delete(node.l, mxl.k)

        return node

    def mmax(self):
        if self.root.r is None:
            node = self.root.l
            while node.r is not None:
                node = node.r
            return node.k

        node = self.root
        node1 = node.r

        while node1.r is not None:
            node = node1
            node1 = node1.r

        if node1.l is not None:
            node1 = node1.l
            while node1.r is not None:
                node1 = node1.r
            return node1.k

        return node.k

    # Проверка сбалансированности дерева по всем узлам
    def obvd(self):
        self._obvd(self.root)

    # Возвращает высоту поддерева и снимает флаг балансировки при разнице > 1
    def _obvd(self, node):
        if node is None:
            return 0

        lh = self._obvd(node.l)
        rh = self._obvd(node.r)

        if abs(lh - rh) > 1:
            self.flag = "NO"

        return max(lh, rh) + 1


tree = derevo()

# Считываем последовательность чисел до завершающего нуля
a = input().split()[:-1]
for x in a:
    tree.add(int(x))

tree.obvd()
print(tree.flag)
```

[файл](./764.%20Сбалансированность.py)

---

## Задача №765. Частоты появления элементов

По данной последовательности постройте дерево, запоминая для каждого элемента его значение и количество его повторений в последовательности.

**Входные данные**

Вводится последовательность целых чисел, заканчивающаяся нулем. Сам ноль в последовательность не входит.

**Выходные данные**

Выведите на экран содержимое дерева в порядке возрастания, по одному элементу на строку. В каждой строке выводите значение элемента, затем, через пробел, укажите, сколько раз он встречается в исходной последовательности.

```
import sys

# Узел дерева с учётом частоты появления ключа
class Node:
    def __init__(self, key):
        self.key = key
        self.count = 1
        self.left = None
        self.right = None

# Вставка ключа либо увеличение счётчика, если ключ уже присутствует
def insert(root, key):
    if root is None: return Node(key)
    if key == root.key:
        root.count += 1
        return root
    elif key < root.key: 
        root.left = insert(root.left, key)
    else: 
        root.right = insert(root.right, key)
    return root

# Симметричный обход выводит значение и количество вхождений по возрастанию ключа
def print_freq(root):
    if root:
        print_freq(root.left)
        print(f"{root.key} {root.count}")
        print_freq(root.right)

if __name__ == "__main__":
    nums = [int(x) for x in sys.stdin.read().split()]
    root = None
    for x in nums:
        if x == 0: break
        root = insert(root, x)
    print_freq(root)
```

[файл](./765.%20Частоты%20появления%20элементов.py)

---

## Задача №2782. Следующий

Реализуйте структуру данных, которая поддерживает множество $S$ целых чисел, с котором разрешается производить следующие операции:

- $\text{add}(i)$ — добавить в множество $S$ число $i$ (если он там уже есть, то множество не меняется);
- $\text{next}(i)$ — вывести минимальный элемент множества, не меньший $i$. Если искомый элемент в структуре отсутствует, необходимо вывести $-1$.

**Входные данные**

Исходно множество $S$ пусто. Первая строка входного файла содержит $n$ — количество операций ($1 \le n \le 300\,000$). Следующие $n$ строк содержат операции. Каждая операция имеет вид либо «$+ i$» либо «$? i$». Операция «$? i$» задает запрос $\text{next}(i)$.

Если операция «$+$» идет во входном файле в начале или после другой операции «$+$», то она задает операцию $\text{add}(i)$. Если же она идет после запроса «$?$», и результат этого запроса был $y$, то выполняется операция $\text{add}((i + y) \bmod 10^9)$.

Во всех запросах и операциях добавления параметры лежат в интервале от $0$ до $10^9$.

**Выходные данные**

Для каждого запроса выведите одно число — ответ на запрос.

```
class Node:
    def __init__(self, k):
        self.k = k
        self.l = None
        self.r = None


class derevo:
    def __init__(self):
        self.root = None
        self.z = []
        self.flag = "YES"

    def add(self, k):
        self.aflag = "DONE"
        self.root = self._add(self.root, k)
        return self.aflag

    def _add(self, node, k):
        if node is None:
            return Node(k)

        if k == node.k:
            self.aflag = "ALREADY"
        elif k < node.k:
            node.l = self._add(node.l, k)
        else:
            node.r = self._add(node.r, k)
        return node

    def search(self, k):
        return self._search(self.root, k)

    def _search(self, node, k):
        if node is None:
            return "NO"
        if k == node.k:
            return "YES"
        elif k < node.k:
            return self._search(node.l, k)
        else:
            return self._search(node.r, k)

    def delete(self, k):
        self.dflag = False
        self.root = self._delete(self.root, k)
        if self.dflag:
            return "DONE"
        else:
            return "CANNOT"

    def _delete(self, node, k):
        if node is None:
            return None

        if k < node.k:
            node.l = self._delete(node.l, k)
        elif k > node.k:
            node.r = self._delete(node.r, k)
        else:
            self.dflag = True

            if node.l is None:
                return node.r
            elif node.r is None:
                return node.l

            mxl = node.l
            while mxl.r is not None:
                mxl = mxl.r

            node.k = mxl.k
            node.l = self._delete(node.l, mxl.k)

        return node

    def mmax(self):
        if self.root.r is None:
            node = self.root.l
            while node.r is not None:
                node = node.r
            return node.k

        node = self.root
        node1 = node.r

        while node1.r is not None:
            node = node1
            node1 = node1.r

        if node1.l is not None:
            node1 = node1.l
            while node1.r is not None:
                node1 = node1.r
            return node1.k

        return node.k

    def obvd(self):
        self._obvd(self.root)

    def _obvd(self, node):
        if node is None:
            return 0

        lh = self._obvd(node.l)
        rh = self._obvd(node.r)

        if abs(lh - rh) > 1:
            self.flag = "NO"

        return max(lh, rh) + 1

    # Поиск минимального ключа в дереве, который >= k
    def n(self, k):
        return self._n(self.root, k, -1)

    def _n(self, node, k, node1):
        if node is None:
            return node1

        if node.k >= k:
            return self._n(node.l, k, node.k)
        else:
            return self._n(node.r, k, node1)


tree = derevo()

n = int(input())

flag = False  # Отмечает, что предыдущей операцией был запрос «?»
y = 0         # Хранит результат последнего запроса «?»

for x in range(n):
    a = input().split()
    a1 = int(a[1])

    if a[0] == '+':
        # Если перед «+» был запрос «?», корректируем добавляемое число с учётом y
        if flag:
            a1 = (a1 + y) % 10**9
        tree.add(a1)
        flag = False

    elif a[0] == '?':
        y = tree.n(a1)
        print(y)
        flag = True
```

[файл](./2782.%20Следующий.py)
