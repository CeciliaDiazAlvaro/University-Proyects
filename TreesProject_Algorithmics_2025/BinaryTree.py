import networkx as nx
import matplotlib.pyplot as plt
class Queue:
    """
    Class representing a circular queue with a size limit.

    Attributes:
    -----------
    head : int
        Index of the front element in the queue.
    tail : int
        Index of the last element in the queue.
    """

    def __init__(self, length: int):
        """
        Initializes an empty circular queue with a maximum capacity.

        Parameters:
        -----------
        length : int
            The maximum capacity of the circular queue.
        """
        self.array = [None] * length  # Redefine items to match the circular queue
        self.head = self.tail = -1
        self.length = length

    def size(self) -> int:
        if self.is_empty():
            return 0
        elif self.tail >= self.head:
            return self.tail - self.head + 1
        else:
            return self.length - (self.head - self.tail - 1)

    def is_full(self) -> bool:
        """
        Checks if the circular queue is full.

        Returns:
        --------
        bool
            True if the circular queue is full, False otherwise.
        """
        if self.is_empty():
            return False  # An empty queue cannot be full
        return (self.tail + 1) % self.length == self.head
    
    def is_empty(self) -> bool:
        """
        Checks if the queue is empty.

        Returns:
        --------
        bool
            True if the queue is empty, False otherwise.
        """
        return self.head == -1 and self.tail == -1

    def enqueue(self, item):
        """
        Adds an element to the circular queue if it is not full.

        Parameters:
        -----------
        item : any type
            The element to add to the circular queue.
        """
        if self.is_full():
            print("Queue is full")
        elif self.head == -1:  # Empty queue
            self.head = self.tail = 0
            self.array[self.tail] = item
        else:
            self.tail = (self.tail + 1) % self.length
            self.array[self.tail] = item

    def dequeue(self):
        """
        Removes and returns the front element of the circular queue.

        Returns:
        --------
        any type
            The front element of the circular queue if it is not empty, None otherwise.
        """
        if self.is_empty():
            print("Queue is empty")
            return None
        elif self.head == self.tail:  # Only one element in the queue
            temp = self.array[self.head]
            self.array[self.head] = None
            self.head = self.tail = -1
            return temp
        else:
            temp = self.array[self.head]
            self.array[self.head] = None
            self.head = (self.head + 1) % self.length
            return temp



class Node:
    def __init__(self, key, value=None):
        """
        Initializes a new Node with a key and an optional value.

        Parameters:
        ----------
        key : any
            Unique identifier for the node.
        value : any, optional
            Additional data associated with the node.
        """
        self._parent = None  # Pointer to the parent node
        self._left = None    # Pointer to the left child
        self._right = None   # Pointer to the right child
        self.key = key       # Key that identifies the node
        self.data = value    # Optional additional data

    def get_left(self) -> 'Node':
        """
        Retrieves the left child of the node.

        Returns:
        -------
        Node or None
        """
        return self._left

    def set_left(self, node) -> None:
        """
        Sets the left child of the node and updates the parent reference.

        Parameters:
        ----------
        node : Node
        """
        self._left = node
        if node is not None:
            node.set_parent(self)

    def get_right(self) -> 'Node':
        """
        Retrieves the right child of the node.

        Returns:
        -------
        Node or None
        """
        return self._right

    def set_right(self, node) -> None:
        """
        Sets the right child of the node and updates the parent reference.

        Parameters:
        ----------
        node : Node
        """
        self._right = node
        if node is not None:
            node.set_parent(self)

    def get_parent(self) -> 'Node':
        """
        Retrieves the parent of the node.

        Returns:
        -------
        Node or None
        """
        return self._parent

    def set_parent(self, node) -> None:
        """
        Sets the parent of the node.

        Parameters:
        ----------
        node : Node
        """
        self._parent = node

    def __str__(self):
        """
        Returns a string representation of the node (its key).
        """
        return f"{self.key}"
    
    def find_node(self, key) -> 'Node':
        """
        Finds a node with the specified key in the subtree rooted at this node.
        """
        if self.key == key:
            return self
        elif key < self.key and self.get_left() is not None:
            return self.get_left().find_node(key)
        elif key > self.key and self.get_right() is not None:
            return self.get_right().find_node(key)
        return None

    
    def show(self,level=0,prefix = "Root")->None:
        """       
        Method to print the binary tree on the screen.
        For simplicity, the levels are tabulated to the right instead of downwards for better visual understanding.

        Parameters:
            level: level at which the current node should be printed
            prefix: whether it is the root node, left child or right child
        
        Returns:
            None 
            Display the tree in the terminal as the function is called by levels

        Example:
            show(self,level:1,prefix = "L--- ")
            Root 15                     
                 L--- 6                   
        """
        #Space to leave for viewing
        space = " " * (level * 4)
        # Print with the information to appear on the screen
        print(f"{space}{prefix} {self}")
        #Recursive calls to child nodes
        if self.get_left() is not None:
            #Show left child node      
            self.get_left().show(level+1,prefix ="L--- ")
        if self.get_right() is not None:
            #Show right child node
            self.get_right().show(level+1,prefix ="R--- ")

    def height(self)->int:
        """
        Method to calculate the height of a binary tree.
        The height is the length of the longest path from the root to a leaf node. It measures the number of levels between nodes

        Parameters:
            It is a method that acts on the object itself
        
        Return:
            int: tree height = 1 + the maximum height of node's children
        """

        # the height of the child nodes is initialized to -1
        l_depth = -1
        r_depth = -1
        # recursive calls to calculate the height of each child node
        if self.get_left() is not None:
            l_depth = self.get_left().height()
        if self.get_right() is not None:
            r_depth = self.get_right().height()

        # The maximum height of the child nodes plus 1 is returned.    
        return max(l_depth, r_depth) + 1

    def find_node(self, key) -> 'Node':
        """
        Finds a node with the specified key in the subtree rooted at this node.
        
        Parameters:
            key: key of the node to find
        
        Return:
            if found: Node with its key and value
            else: None
        """
        #If the key of the current node matches the search key, the node is returned
        if self.key == key:
            return self
        #Taking advantage of binary search tree properties
        #If the value of the search key is less than that of the current node, 
        # the left node will be taken, route with values ​​less than the current node.
        elif key < self.key and self.get_left() is not None:
            #Recursive call
            return self.get_left().find_node(key)
         #If the value of the search key is greater than that of the current node, 
        # the right node will be taken, route with values ​greater than the current node.
        elif key > self.key and self.get_right() is not None:
            return self.get_right().find_node(key)
        #If the end of the tree has been reached and the desired key has not been found
        return None
    
    def min_key(self):
        """
        Finds the node with the minimum key in the subtree.

        Returns:
        -------
        Node
        """
        current = self
        while current.get_left() is not None:
            current = current.get_left()
        return current
    
    def successor(self):
        """
        Finds the in-order successor of the current node.

        Returns:
        -------
        Node or None
        """
        if self.get_right() is not None:
            return self.get_right().min_key()
        
        current = self
        parent = self.get_parent()
        while parent is not None and current == parent.get_right():
            current = parent
            parent = parent.get_parent()
        
        return parent
        
    def pre_order(self) ->None:
        """
        Function to print the parent, the left child, and finally the right child

        Parameters:
            acts on the class
        
        Return:
            The nodes are displayed on the screen with the established order
        """
        if self:
            #The nod is printed
            print(self)
            #recursive call with the left child
            #Next to be printed
            if self.get_left():
                self.get_left().pre_order()
            #recursive call with the right child 
            #Last to be printed   
            if self.get_right():
                self.get_right().pre_order()

    def in_order(self)->None:
        """
        Function to print the left child,the parent and finally the right child

        Parameters:
            acts on the class
        
        Return:
            The nodes are displayed on the screen with the established order
        """
        if self:
            if self.get_left():
             #First, go down as far as possible to the left.
                self.get_left().in_order()
            #The elements on the left are printed first.
            print(self)
            #Finally the elements on the right are printed
            if self.get_right():
                self.get_right().in_order()

    def post_order(self)->None:
        """
        Function to print the left child,the right child and finally the parent

        Parameters:
            acts on the class
        
        Return:
            The nodes are displayed on the screen with the established order
        """
        if self:
            #First the left branch is visited
            if self.get_left():
                self.get_left().post_order()
            #Visit the right branch
            if self.get_right():
                self.get_right().post_order()
            #Print node
            print(self)

    def count_nodes(self)->int:
        """
        Method to count the number of nodes contained in the tree

        Parameters:
            The method acts on the object itself
        
        Return:
            int: Number of nodes in the tree
        
        """
        #Start by counting the current node
        count = 1 
        #The nodes after its left child are counted by recursive call
        if self.get_left():
            count += self.get_left().count_nodes()
        ##The nodes after its right child are counted by recursive call
        if self.get_right():
            count += self.get_right().count_nodes()

        return count
    
    def average_depth_node(self,depth):
        """
        Method to calculate the average depth of the leaf nodes.

        Parameters:
            The method acts on the object itself
        
        Return:
            float: average of the depth of all leaf nodes in the tree
        """

        if self is None:
            return []

        # If the node is a leaf
        if self.get_left() is None and self.get_right() is None:
            return [depth]

        # Initialize empty list
        leaves_depths = []

        # If there is a left child, call recursively
        if self.get_left() is not None:
            leaves_depths  += self.get_left().average_depth_node(depth + 1)

        # If there is a right child, call recursively
        if self.get_right() is not None:
            leaves_depths += self.get_right().average_depth_node(depth + 1)

        return leaves_depths

    def longest_path_node(self):
        """
        Method for calculating the longest path in a tree from leaf to root
        Parameters:
            The method acts on the object itself
        
        Return:
            list: List of nodes' values that form the longest route
        """

        if self is None:
            return []
        #Recursive calls to the possible paths of the child nodes
        if self.get_left():
            left_path = self.get_left().longest_path_node()
        else:
            left_path = []
        if self.get_right():
            right_path = self.get_right().longest_path_node()
        else:
            right_path = []
        #Checking and returning the longest path
        if len(left_path)>len(right_path):
            return left_path + [self.key]
        else:
            return right_path + [self.key]

 

class BinaryTree:

    def __init__(self, root: Node):
        """
        Initializes the binary tree with a root node.

        Parameters:
        ----------
        root : Node
            The root node of the binary tree.
        """
        self.root = root

    def insert(self,key:str,value=None)-> None:
        """
        Method to insert a new node with its respective key and possible value.

        Parameters:
            key: key of the new node to insert
            value: Possible value of the node to install
                    None by default
        
        Return:
            None
            Inserts the new node into the binary tree in its correct position

        Example:
            node_to_insert =(5,5)

            Root 15                    Root 15
               L--- 6                     L--- 6
                  L--- 3                      L--- 3
                      L--- 2                      L--- 2
                      R--- 4                      R--- 4
                                                      R--- 5
                  R--- 7                      R--- 7
               R---18                     R---18
                  L--- 17                     L--- 17
                  R--- 20                     R--- 20                                                                                      
        """
        # Create the new node with the entered value and key
        new_node= Node(key,value)
        # The tree is traversed starting from the root until the insertion point is found.
        node= self.root
        # If the tree is empty, the node will be the root.
        if node == None:
            self.root = new_node
        
        else:
            # Insertion point search
            while node:
                parent = node
                # It is taken into account that in every binary tree the nodes with a lower value than the current one are on the left
                # Those with a higher value are on the right.
                if new_node.key < node.key:
                    node = node.get_left()
                else:
                    node=node.get_right()
            # Inserting the node at the position already found
            # Check if it is greater or lower than the node that will be its parent to put it in the correct position
            if new_node.key<parent.key:
                parent.set_left(new_node)
            else:
                parent.set_right(new_node)
            new_node.set_parent(parent)
        return

    def show(self)->None:
        """       
        Method to print the binary tree on the screen.
        For simplicity, the levels are tabulated to the right instead of downwards for better visual understanding.

        Parameters:
            It does not require any parameters
            It is a method that acts on the object itself
        
        Returns:
            None 
            Display the tree in the terminal  

        Example:
            tree.show()  
            Root 15                   
               L--- 6                   
                  L--- 3                      
                      L--- 2                   
                      R--- 4                                                   
                  R--- 7                    
               R---18                    
                  L--- 17                     
                  R--- 20 
        """

        #It is delegated to the show function defined in the node class
        self.root.show()
    
    def height(self)->int:
        """
        Method to calculate the height of a binary tree.
        The height is the length of the longest path from the root to a leaf node. It measures the number of levels between nodes
        The calculation is delegated to the high method defined in the node class.
        Parameters:
            It is a method that acts on the object itself
        
        Return:
            int: tree height 

        Example: 
            Root 15                   
               L--- 6                   
                  L--- 3                      
                      L--- 2                   
                      R--- 4                                                   
                  R--- 7                    
               R---18                    
                  L--- 17                     
                  R--- 20

            Height = 3  
        """
        
        #If the tree is empty or consists only of the root node, its height is zero.
        if self.root is None or (self.root.get_left()==None and self.root.get_right()==None):
            return 0
        # Otherwise it is delegated to the function defined in the node class.
        else:
            return self.root.height()
    
    def find_node(self, key)->'Node':
        """
        Search and return a node in the binary tree by its key

        Parameters:
            key: key of the node to find
        
        Return:
            if found: Node with its key and value
            else: None
        """
        #Check if the tree is empty
        if self.root is None:
            return None
        #The search is delegated to the find function of the Node class
        else:
            return self.root.find_node(key)
            

    def delete(self, key) -> None:
        """
        Method to remove the node with the specified key from the binary search tree.

        Parameters:
            key : The key of the node to delete.

        Returns:
            The method acts on the tree itself by removing the node from it.
        
        Example:
          delete(18)

          Root 15                        Root 15                 
               L--- 6                         L--- 6                 
                  L--- 3                          L--- 3                    
                      L--- 2                          L--- 2               
                      R--- 4                          R--- 4                                                  
                  R--- 7                          R--- 7                 
               R---18                         R---20                 
                  L--- 17                         L--- 17                   
                  R--- 20

        """
        # It is verified that the node to be deleted is in the tree
        node_to_delete = self.find_node(key)
        if node_to_delete is None:
            return 
        # The parent of the node is saved in a variable  
        parent = node_to_delete.get_parent()

        # The three possible cases of the node are evaluated
        # Case 1: Node to be deleted has no children
        if node_to_delete.get_left() is None and node_to_delete.get_right() is None:
            # If the node to be deleted has no parent, it is the root node.
            if parent is None: 
                self.root = None
            #Check whether the node was the left or right child of its parent. 
            #Now the parent will point to None on that side, no longer having the node as a child  
            elif node_to_delete == parent.get_left():
                parent.set_left(None)
            else:
                parent.set_right(None)

        #Case 2: The node only has one child
        #Check if it has a left or right child
        elif node_to_delete.get_left() is None or node_to_delete.get_right() is None:
            child = node_to_delete.get_left() if node_to_delete.get_left() is not None else node_to_delete.get_right()
            #Update pointers conecting child with granparent
            #If the node to be deleted is the root
            if parent is None: 
                #The child is the new root
                self.root = child
                self.root.set_parent(None)
            #Child takes the father's place
            elif node_to_delete == parent.get_left():
                parent.set_left(child)
            else:
                parent.set_right(child)

        # Case 3: The node has two children
        else:
            #The successor of the node to be deleted is found
            successor = node_to_delete.successor() 
            if successor is not None:
                temp_node = Node(successor.key, successor.data)
                self.delete(successor.key) 
                #The successor takes the position of the node to be deleted 
                swap_contents(node_to_delete, temp_node) 

    def skew(self)->bool:
        """
        Method that checks whether the binary tree is leaning or not.

        Parameters:
            The method acts on the object itself
        
        Return:
            bool:True if the tree is leaning, False otherwise
        """

        #Recursive calls to the height function to obtain the height of each subtree
        if self.root.get_left():
            l_height = self.root.get_left().height()
        else:
            l_height = 0
        if self.root.get_right():
            r_height = self.root.get_right().height()
        else:
            r_height = 0

        #If the height difference between each subtree is greater than 1, then the tree is tilted.
        if abs(l_height-r_height) <= 1:
            return False
        else:
            return True
        
    def count_nodes_tree(self) ->int:
        """
        Method to count the number of nodes contained in the tree

        Parameters:
            The method acts on the object itself
        
        Return:
            int: Number of nodes in the tree

        Example:
          Root 15                   
               L--- 6                   
                  L--- 3                      
                      L--- 2                   
                      R--- 4                                                   
                  R--- 7                    
               R---18                    
                  L--- 17                     
                  R--- 20

          Nodes: 9
        """
        #Return 0 if the tree is empty
        if self.root is None:
            return 0
        #It is delegated to the count-nodes function of the Node class
        node = self.root
        return node.count_nodes()
    
    def is_balanced_tree(self):
        """
        Method that checks whether the binary tree is balanced or not.

        Parameters:
            The method acts on the object itself
        
        Return:
            bool:True if the tree is balanced, False otherwise
        """
        #Check if the tree is empty
        if self.root == None:
            return "Empty tree"
        
        else:
            #The height of the possible left and right children of the tree is checked by calling the height function
            if self.root.get_left():
                left=self.root.get_left().height() 
            else:
                left = 0

            if self.root.get_right():
                right=self.root.get_right().height() 
            else:
                right = 0 
        #The tree is balanced if the height difference is not greater than one          
        if abs(left-right) <= 1:
            return True
        return False
 
    def average_depth(self) ->float:
        """
        Method to calculate the average depth of the leaf nodes.

        Parameters:
            The method acts on the object itself
        
        Return:
            float: average of the depth of all leaf nodes in the tree
        
        Example:
            Root 15                   
                L--- 6                   
                    L--- 3                      
                        L--- 2                   
                        R--- 4                                                   
                    R--- 7                    
                R---18                    
                    L--- 17                     
                    R--- 20
                    
            Average depth: 2
        """
        #Check the tree is not empty
        if self.root is None:
            return 0
        #It is delegated to the average_depth_node function of the Node class
        depth= self.root.average_depth_node(0)
        # Average depths
        return sum(depth)//len(depth)
    
    def longest_path(self)->list:
        """
        Method for calculating the longest path in a tree from leaf to root
        Parameters:
            The method acts on the object itself
        
        Return:
            list: List of nodes' values that form the longest route
        
        Example:
            Root 15                   
                L--- 6                   
                    L--- 3                      
                        L--- 2                   
                        R--- 4                                                   
                    R--- 7                    
                R---18                    
                    L--- 17                     
                    R--- 20
                    
            Longest path: [4,3,6,15]
        """
        #Check is the tree is empty
        if self.root is None:
            print("Empty tree")
        #It is delegated to the longest_path_node method of the Node class
        longest_path = self.root.longest_path_node()
        return longest_path
         


def swap_contents(node1:Node, node2:Node):
    """
    Swaps the keys and data of two nodes, keeping pointers unchanged.

    Parameters:
    ----------
    node1 : Node
    node2 : Node
    """
    node1.key, node2.key = node2.key, node1.key
    node1.data, node2.data = node2.data, node1.data
        
def pre_order(tree: BinaryTree) ->None:
    """
    Function to print the tree in preorder

    Parameters:
        tree (BinaryTree): Binary search tree to be printed
    
    Return:
        The tree is displayed on the screen with the established order
    
    Example:
          Root 15                   
               L--- 6                   
                  L--- 3                      
                      L--- 2                   
                      R--- 4                                                   
                  R--- 7                    
               R---18                    
                  L--- 17                     
                  R--- 20
           Pre-orden: 15,6,3,2,4,7,18,17,20     
    """
    #Check that there are nodes in the tree
    node = tree.root
    if node:
        #It is delegated to the pre-order function of the Node class
        node.pre_order()

def in_order(tree: BinaryTree) ->None:
    """
    Function to print the tree in OrdenCentral

    Parameters:
        tree (BinaryTree): Binary search tree to be printed
    
    Return:
        The tree is displayed on the screen with the established order
    
    Example:
          Root 15                   
               L--- 6                   
                  L--- 3                      
                      L--- 2                   
                      R--- 4                                                   
                  R--- 7                    
               R---18                    
                  L--- 17                     
                  R--- 20
           Orden central: 2,3,4,6,7,15,17,18,20    
    """
    #Check that there are nodes in the tree
    node = tree.root
    if node:
        #It is delegated to the in-order function of the Node class
        node.in_order()
        
def post_order(tree: BinaryTree) ->None:
    """
    Function to print the tree in Postorden

    Parameters:
        tree (BinaryTree): Binary search tree to be printed
    
    Return:
        The tree is displayed on the screen with the established order
    
    Example:
          Root 15                   
               L--- 6                   
                  L--- 3                      
                      L--- 2                   
                      R--- 4                                                   
                  R--- 7                    
               R---18                    
                  L--- 17                     
                  R--- 20
           Post-orden: 2,4,3,7,6,17,20,18,15    
    """

    #Check that there are nodes in the tree
    node = tree.root
    if node:
        #It is delegated to the post-order function of the Node class
        node.post_order()

def level_order(tree: BinaryTree) ->None:
    """
    Function to print the tree by levels from left to right

    Parameters:
        tree (BinaryTree): Binary search tree to be printed
    
    Return:
        The tree is displayed on the screen with the established order
    
    Example:
          Root 15                   
               L--- 6                   
                  L--- 3                      
                      L--- 2                   
                      R--- 4                                                   
                  R--- 7                    
               R---18                    
                  L--- 17                     
                  R--- 20
           Por Niveles: 15,6,18,3,7,17,20,2,4    
    """
    #Start with the root node
    node = tree.root
    if node:
        #A queue is created to insert in the nodes
        queue=Queue(10)
        queue.enqueue(node)
        while not queue.is_empty():
            #The first element inserted into the queue is printed
            node = queue.dequeue()
            print(node)
            #The left child is saved first and then the right child to ensure that they will be dequeued and printed in that order (FIFO)
            if node.get_left():
                queue.enqueue(node.get_left())
            if node.get_right():
                queue.enqueue(node.get_right())
    #If the tree is empty there is nothing to print
    else:
        return
    
def plot_tree(tree, title="Árbol Binario"):
    """
    Function using the matplotlib and networkx libraries to plot the generated trees.
    All constants can be modified to customize the design as desired.
    
    Parameters:
        tree(BinaryTree): Tree to plot
        title(str)
    
    Returs:
        Plots the created tree
    """
    #Constants
    NODE_SIZE   = 2000
    H_SPACING   = 2.0   
    V_SPACING   = 1.5    
    FIGSIZE     = (15, 10)  
    NODE_COLOR  = "lightblue"
    FONT_SIZE   = 10
    FONT_WEIGHT = "bold"
  

    # 1) Construction of the graph
    G = nx.DiGraph()
    def _add_edges(node):
        if node is None:
            return
        if node._left:
            G.add_edge(str(node.key), str(node._left.key))
            _add_edges(node._left)
        if node._right:
            G.add_edge(str(node.key), str(node._right.key))
            _add_edges(node._right)
    if not tree.root:
        print("El árbol está vacío.")
        return
    _add_edges(tree.root)

    # 2) Position in‑order
    pos = {}
    def _assign_pos(node, depth=0, x_ctr=[0]):
        if node is None:
            return
        _assign_pos(node._left,  depth+1, x_ctr)
        x = x_ctr[0] * H_SPACING
        y = -depth * V_SPACING
        pos[str(node.key)] = (x, y)
        x_ctr[0] += 1
        _assign_pos(node._right, depth+1, x_ctr)

    _assign_pos(tree.root)

    # 3) Drawing
    fig, ax = plt.subplots(figsize=FIGSIZE)
    nx.draw(
        G, pos,
        with_labels=True,
        node_size=NODE_SIZE,
        node_color=NODE_COLOR,
        font_size=FONT_SIZE,
        font_weight=FONT_WEIGHT,
        arrows=False,
        ax=ax
    )
    ax.set_title(title, fontsize=16, fontweight=FONT_WEIGHT)
    ax.axis('off')
    plt.tight_layout()
    plt.show()


#Test functions
def built_tree():

    root = Node(15, 15)
    root_left = Node(6, 6)
    root.set_left(root_left)

    root_right = Node(18, 18)
    root.set_right(root_right)

    root_right.set_left(Node(17, 17))
    root_right.set_right(Node(20, 20))

    root_left.set_left(Node(3, 3))
    root_left.set_right(Node(7, 7))

    root_left.get_left().set_left(Node(2, 2))
    root_left.get_left().set_right(Node(4, 4))

    tree = BinaryTree(root)
    return tree


def test_insert(tree:'BinaryTree'):
    print("Insertion:")
    tree.insert(25)
    plot_tree(tree, title="Binary Tree with 25 added")
    tree.show()
    tree.insert(36)
    tree.show()
    plot_tree(tree, title="Binary Tree with 36 added")

def test_delete(tree:'BinaryTree'):

    print("Removing nodes 17 and 3")
    tree.delete(17)
    tree.show()
    plot_tree(tree, title="Binary Tree with 17 removed")
    tree.delete(3)
    plot_tree(tree, title="Binary Tree with 3 removed")
    tree.show()

def test_pre_order(tree:'BinaryTree'):
    print("Preorden:")
    print("Expected: 15, 6, 4, 2, 7, 18, 20, 25, 36")
    pre_order(tree)

def test_in_order(tree:'BinaryTree'):
    print("Orden central:")
    print("Expected: 2, 4, 6, 7, 15, 18, 20, 25, 36")
    in_order(tree)

def test_post_order(tree:'BinaryTree'):
    print("Postorden")
    print("Expected: 2, 4, 7, 6, 36, 25, 20, 18, 15")
    post_order(tree)

def test_level_order(tree:'BinaryTree'):
    print("Por Niveles:")
    print("Expected: 15, 6, 18, 4, 7, 20, 2, 25, 36")
    level_order(tree)

def test_num_nodes(tree:'BinaryTree'):
    print("Current number of nodes:")
    print("Expected: 9")
    print("Real:",tree.count_nodes_tree())
    print("Number of nodes after adding a node:")
    print("Expected:10")
    tree.insert(84)
    print("Real:",tree.count_nodes_tree())

def test_is_balanced(tree:'BinaryTree'):
    tree.show() 
    print("Is the tree balanced?")
    print("Expected: False") 
    print("Real:",tree.is_balanced_tree())
    print("Is the tree leaning?")
    print("Expected:True")
    print("Real:",tree.skew())

def test_average_depth(tree: 'BinaryTree'):
    print("Leaf node depth")
    print("Expected: 3")
    print("Real:",tree.average_depth())

def test_longest_path(tree:'BinaryTree'):
    print("Longest path (leaf->root)")
    tree.show()
    print("Expected: [84,36, 25, 20, 18, 15]")
    print("Real:", tree.longest_path())

if __name__ == "__main__":

    tree=built_tree()
    test_insert(tree)
    test_delete(tree)
    test_pre_order(tree)
    test_in_order(tree)
    test_post_order(tree)
    test_level_order(tree)
    test_num_nodes(tree)
    test_is_balanced(tree)
    test_average_depth(tree)
    test_longest_path(tree)
    
   

    
