import networkx as nx
import matplotlib.pyplot as plt
from enum import Enum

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
        
class Color(Enum):
    RED = 0
    BLACK = 1

class RBNode:

    def __init__(self, key, value=None, color=Color.RED):
        # Pointer to parent, left, and right children
        self._parent = None
        self._left = None
        self._right = None
        # Key that identifies the node
        self.key = key
        # Additional data
        self.data = value
        # Color of the node
        self.color = color

    def is_red(self) -> bool:
        """
        Checks if the node is red.
        """
        return self.color == Color.RED

    def is_black(self) -> bool:
        """
        Checks if the node is black.
        """
        return self.color == Color.BLACK

    def set_red(self) -> None:
        """
        Sets the node color to red.
        """
        self.color = Color.RED

    def set_black(self) -> None:
        """
        Sets the node color to black.
        """
        self.color = Color.BLACK

    def get_left(self) -> 'RBNode':
        """
        Gets the left child node.
        """
        return self._left

    def set_left(self, node) -> None:
        """
        Sets the left child node.
        """
        self._left = node
        if node is not None:
            node._parent = self

    def get_right(self) -> 'RBNode':
        """
        Gets the right child node.
        """
        return self._right

    def set_right(self, node) -> None:
        """
        Sets the right child node.
        """
        self._right = node
        if node is not None:
            node._parent = self

    def get_parent(self) -> 'RBNode':
        """
        Gets the parent node.
        """
        return self._parent

    def set_parent(self, node) -> None:
        """
        Sets the parent node.
        """
        self._parent = node

    def __str__(self):
        """
        Returns a string representation of the node, showing the key and color.
        """
        color_str = "R" if self.is_red() else "B"
        return f"{self.key} ({color_str})"

    def show(self, level=0, prefix="Root: ")->None:
        """
        Displays the node and its descendants hierarchically, including color information.
        Parameters:
            level: level at which the current node should be printed
            prefix: whether it is the root node, left child or right child
        
        Returns:
            None 
            Display the tree in the terminal as the function is called by levels

        Example:
            show(self,level:1,prefix = "L--- ")
            Root 15 (B)                     
                 L--- 6 (R)                  
        """
        #Space to leave for viewing
        indent = " " * (level * 4)
        # Print with the information to appear on the screen
        print(f"{indent}{prefix}{self}")
        #Recursive calls to child nodes
        if self.get_left() is not None and self.get_left().get_left() is not None:
            #Show left child node
            self.get_left().show(level + 1, prefix="L--- ")
        if self.get_right() is not None and self.get_right().get_right() is not None:
            #Show right child node
            self.get_right().show(level + 1, prefix="R--- ")

    def height(self,NIL):
        """
        Method to calculate the height of a RBTree.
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
        if self.get_left() is not NIL:
            l_depth = self.get_left().height(NIL)
        if self.get_right() is not NIL:
            r_depth = self.get_right().height(NIL)
        # The maximum height of the child nodes plus 1 is returned. 
        return max(l_depth, r_depth) + 1
    
    def find_node(self,key,NIL):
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
        #Taking advantage of binary tree properties
        #If the value of the search key is less than that of the current node, 
        # the left node will be taken, route with values ​​less than the current node.
        elif key < self.key and self.get_left() is not NIL:
            #Recursive call
            return self.get_left().find_node(key, NIL)
        #If the value of the search key is greater than that of the current node, 
        # the right node will be taken, route with values ​greater than the current node.
        elif key > self.key and self.get_right() is not NIL:
            return self.get_left().find_node(key, NIL)
        #If the end of the tree has been reached and the desired key has not been found
        return None
    
    def pre_order(self,NIL) ->None:
        """
        Method to print the parent, the left child, and finally the right child

        Parameters:
            acts on the class
        
        Return:
            The nodes are displayed on the screen with the established order
        """
        if self is not NIL:
            #The nod is printed
            print(self)
            #recursive call with the left child
            #Next to be printed
            if self.get_left() is not NIL:
                self.get_left().pre_order(NIL)
            #recursive call with the right child 
            #Last to be printed   
            if self.get_right() is not NIL:
                self.get_right().pre_order(NIL)

    def in_order(self,NIL)->None:
        """
        Method to print the left child,the parent and finally the right child

        Parameters:
            acts on the class
        
        Return:
            The nodes are displayed on the screen with the established order
        """
        if self is not NIL:
            if self.get_left() is not NIL:
             #First, go down as far as possible to the left.
                self.get_left().in_order(NIL)
            #The elements on the left are printed first.
            print(self)
            #Finally the elements on the right are printed
            if self.get_right() is not NIL:
                self.get_right().in_order(NIL)

    def post_order(self,NIL)->None:
        """
        Mthod to print the left child,the right child and finally the parent

        Parameters:
            acts on the class
        
        Return:
            The nodes are displayed on the screen with the established order
        """
        if self is not NIL:
            #First the left branch is visited
            if self.get_left() is not NIL:
                self.get_left().post_order(NIL)
            #Visit the right branch
            if self.get_right() is not NIL:
                self.get_right().post_order(NIL)
            #Print node
            print(self)

    def count_nodes(self, NIL)->int:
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
        if self.get_left() != NIL:
            count += self.get_left().count_nodes(NIL)
        ##The nodes after its right child are counted by recursive call
        if self.get_right() != NIL:
            count += self.get_right().count_nodes(NIL)

        return count
    
    def average_depth_node(self,depth,NIL):
        """
        Method to calculate the average depth of the leaf nodes.

        Parameters:
            The method acts on the object itself
        
        Return:
            float: average of the depth of all leaf nodes in the tree
        """

        if self is NIL:
            return []

        # If the node is a leaf
        if self.get_left() is NIL and self.get_right() is NIL:
            return [depth]

        # Initialize empty list
        leaves_depths = []

        # If there is a left child, call recursively
        if self.get_left() is not NIL:
            leaves_depths  += self.get_left().average_depth_node(depth + 1,NIL)

        # If there is a right child, call recursively
        if self.get_right() is not NIL:
            leaves_depths += self.get_right().average_depth_node(depth + 1,NIL)

        return leaves_depths

    def longest_path_node(self,NIL):
        """
        Method for calculating the longest path in a tree from leaf to root
        Parameters:
            The method acts on the object itself
        
        Return:
            list: List of nodes' values that form the longest route
        """

        if self is NIL:
            return []
        #Recursive calls to the possible paths of the child nodes
        if self.get_left() is not NIL:
            left_path = self.get_left().longest_path_node(NIL)
        else:
            left_path = []
        if self.get_right() is not NIL:
            right_path = self.get_right().longest_path_node(NIL)
        else:
            right_path = []
        #Checking and returning the longest path
        if len(left_path)>len(right_path):
            return left_path + [self.key]
        else:
            return right_path + [self.key]
        
class RedBlackTree:

    def __init__(self, root: RBNode = None):

        self.NIL = RBNode(None)
        self.NIL.set_black()
        self.NIL.set_left(None)
        self.NIL.set_right(None)

        self.root = self.NIL
        if root is not None:
            self.insert(root.key, root.data)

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
            Root 15 (B)                  
               L--- 4(R)                   
                  L--- 3 (B)                     
                      L--- 2  (R)                                                                   
                  R--- 10 (B)                   
               R---20  (B)                    
                  L--- 17 (R)                    
                  R--- 21 (R)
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
            Root 15 (B)                  
               L--- 4(R)                   
                  L--- 3 (B)                     
                      L--- 2  (R)                                                                   
                  R--- 10 (B)                   
               R---20  (B)                    
                  L--- 17 (R)                    
                  R--- 21 (R)

            Height = 3  
        """
        
        #If the tree is empty or consists only of the root node, its height is zero.
        if self.root is None or (self.root.get_left()==None and self.root.get_right()==None):
            return 0
        # Otherwise it is delegated to the function defined in the node class.
        else:
            return self.root.height(self.NIL)
          
    def find_node(self, key)->'RBNode':
        """
        Search and return a node in the binary tree by its key

        Parameters:
            key: key of the node to find
        
        Return:
            if found: Node with its key and value
            else: None
        """
        #Check if the tree is empty
        if self.root is self.NIL:
            return None
        #The search is delegated to the find function of the Node class
        else:
            return self.root.find_node(key,self.NIL)
        
    def left_rotate(self, x: RBNode):
        """
        Performs a left rotation on the node x.
        """
        y = x.get_right()  # Set y
        x.set_right(y.get_left())  # Turn y's left subtree into x's right subtree
        if y.get_left() != self.NIL:
            y.get_left().set_parent(x)  # Update parent of y's left subtree

        y.set_parent(x.get_parent())  # Link y's parent to x's parent
        if x.get_parent() is self.NIL:  # x was the root
            self.root = y
        elif x == x.get_parent().get_left():  # x was a left child
            x.get_parent().set_left(y)
        else:  # x was a right child
            x.get_parent().set_right(y)

        y.set_left(x)  # Put x on y's left
        x.set_parent(y)

    def right_rotate(self, y: RBNode):
        """
        Performs a right rotation on the node x.
        """
        x = y.get_left()  # Set x
        y.set_left(x.get_right())  # Turn x's right subtree into y's left subtree
        if x.get_right() != self.NIL:
            x.get_right().set_parent(y)  # Update parent of x's right subtree

        x.set_parent(y.get_parent())  # Link x's parent to y's parent
        if y.get_parent() is self.NIL:  # y was the root
            self.root = x
        elif y == y.get_parent().get_right():  # y was a right child
            y.get_parent().set_right(x)
        else:  # y was a left child
            y.get_parent().set_left(x)

        x.set_right(y)  # Put y on x's right
        y.set_parent(x)

    def tree_minimum(self, node: RBNode) -> RBNode:
        """
        Finds the node with the minimum key in the subtree rooted at node.
        """
        while node.get_left() != self.NIL:
            node = node.get_left()
        return node

    def insert(self, key:str, value=None)->None:
        """
        Method to insert a new node with its respective key and possible value.

        Parameters:
            key: key of the new node to insert
            value: Possible value of the node to install
                    None by default
        
        Return:
            None
            Inserts the new node into the binary tree in its correct position

        """
        y = self.NIL
        x = self.root

        z = RBNode(key, value)
        # Traverse the tree to find the insertion point
        while x != self.NIL:
            y = x
            if z.key < x.key:
                x = x.get_left()
            else:
                x = x.get_right()

        # Set the parent of z
        z.set_parent(y)
        #If the tree is empty
        if y is self.NIL:  
            self.root = z
        elif z.key < y.key:
            y.set_left(z)
        else:
            y.set_right(z)

        # Initialize the new node's children and color
        z.set_left(self.NIL)
        z.set_right(self.NIL)
        z.set_red()

        # Fix the Red-Black Tree properties
        self.insert_fixup(z)

    def insert_fixup(self, z: RBNode)->None:
        """        
        Method to restore the properties of the red-black tree after inserting a new node   
        
        Parameters:
            z(RBNode): Node to be considered
        
        Returns:
            None
            Resets the properties of the red-black tree

        """

        while z.get_parent().is_red():
            # z's parent is a left child
            if z.get_parent() == z.get_parent().get_parent().get_left(): 
                # z's uncle 
                y = z.get_parent().get_parent().get_right() 
                 # Case 1: z's uncle is red
                if y.is_red(): 
                    z.get_parent().set_black()
                    y.set_black()
                    z.get_parent().get_parent().set_red()
                    z = z.get_parent().get_parent()
                else:
                    # Case 2: z is a right child
                    if z == z.get_parent().get_right():  
                        z = z.get_parent()
                        self.left_rotate(z)
                    # Case 3: z is a left child
                    z.get_parent().set_black()
                    z.get_parent().get_parent().set_red()
                    self.right_rotate(z.get_parent().get_parent())
            else:  
                # z's parent is a right child
                # z's uncle
                y = z.get_parent().get_parent().get_left() 
                # Case 1: z's uncle is red
                if  y.is_red():  
                    z.get_parent().set_black()
                    y.set_black()
                    z.get_parent().get_parent().set_red()
                    z = z.get_parent().get_parent()
                else:
                    # Case 2: z is a left child
                    if z == z.get_parent().get_left():  
                        z = z.get_parent()
                        self.right_rotate(z)
                    # Case 3: z is a right child
                    z.get_parent().set_black()
                    z.get_parent().get_parent().set_red()
                    self.left_rotate(z.get_parent().get_parent())

        self.root.set_black()

    def transplant(self,u:'RBNode',v:'RBNode'):
        """
        Method to replace a subtree with another as a child of its parent
        
        Parameters:
            u(RBNode): Subtree node to be replaced
            v(RBNode): Subtree node that replaces
        
        Returns:
            None 
            The change is made to the tree
        """
        #If u is the root
        if u.get_parent()==self.NIL:
            self.root = v
        #Check is u is left or right child
        elif u.get_parent().get_left()== u:
            u.get_parent().set_left(v)
        else:
            u.get_parent().set_right(v)
        #Set u's parent as the new v parent
        v.set_parent(u.get_parent())

    def delete(self,key)->None:
        """
        Method to remove the node with the specified key from the binary search tree.

        Parameters:
            key : The key of the node to delete.

        Returns:
            The method acts on the tree itself by removing the node from it.
        """
        #Check that the node is on the tree
        z= self.find_node(key)
        if z is self.NIL:
            return
        else:
            y=z
            #Save the original color
            y_original_color = y.color
            #Check if z has no children, one or two
            if z.get_left()==self.NIL:
                #Replace z by its right child
                x = z.get_right()
                self.transplant(z,x)
            elif z.get_right()==self.NIL:
                #Replace z by its left child
                x=z.get_left()
                self.transplant(z,x)
            else:
                #Find z successor
                y= self.tree_minimum(z.get_right())
                y_original_color = y.color
                x = y.get_right()
                #If y is farther down the tree
                if y != z.get_right():
                    #Replace y by its right child
                    self.transplant(y,y.get_right())
                    #z’s right child becomes y’s right child
                    y.set_right(z.get_right())
                    y.get_right().set_parent(z)
                else:
                    x.set_parent(y)
                #Replace z by its successor y and give z’s left child to y
                self.transplant(z,y)
                y.set_left(z.get_left())
                y.get_left().set_parent(y)
                y.color=z.color
            if y_original_color==  Color.BLACK:
                #Call fix-up to restore the rbt properties
                self.delete_fixup(x)

    def delete_fixup(self,x:'RBNode')->None:
        """        
        Method to restore the properties of the red-black tree after removing a  node   
        
        Parameters:
            x(RBNode): Node to be considered
        
        Returns:
            None
            Resets the properties of the red-black tree

        """

        while x != self.root and x.is_black():
            #x left child
            if x == x.get_parent().get_left():
                # w is x’s sibling
                w = x.get_parent().get_right()
                # Case 1: x’ sibling is RED
                if w.is_red():
                    w.set_black()
                    x.get_parent().set_red()
                    self.left_rotate(x.get_parent())
                    w=x.get_parent().get_right()
                #Case 2: w is BLACK and both w childs are BLACK
                if w.get_left().is_black() and w.get_right().is_black():
                    w.set_red()
                    x = x.get_parent()
                else:
                    #Case 3: w is BLACK, w’s left is RED and w’s right child is BLACK
                    if w.get_right().is_black():
                        w.get_left().set_black()
                        w.set_red()
                        self.right_rotate(w)
                        w = x.get_parent().get_right()
                    #Case 4: w is BLACK, w’s right child is RED
                    w.color = x.get_parent().color
                    x.get_parent().set_black()
                    w.get_right().set_black()
                    self.left_rotate(x.get_parent())
                    x=self.root
            else:
                #x right child
                w = x.get_parent().get_left()
                #Case 1: x’ sibling is RED
                if w.is_red():
                    w.set_black()
                    x.get_parent().set_red()
                    self.right_rotate(x.get_parent())
                    w=x.get_parent().get_left()
                #Case 2: w is BLACK and both w childs are BLACK
                if w.get_left().is_black() and w.get_right().is_black():
                    w.set_red()
                    x = x.get_parent()
                else:
                    #Case 3: w is BLACK, w’s left is RED and w’s right child is BLACK
                    if w.get_left().is_black():
                        w.get_right().set_black()
                        w.set_red()
                        self.left_rotate(w)
                        w = x.get_parent().get_left()
                    #Case 4: w is BLACK, w’s right child is RED
                    w.color = x.get_parent().color
                    x.get_parent().set_black()
                    w.get_left().set_black()
                    self.right_rotate(x.get_parent())
                    x=self.root
        x.set_black()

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
            l_height = self.root.get_left().height(self.NIL)
        else:
            l_height = 0
        if self.root.get_right():
            r_height = self.root.get_right().height(self.NIL)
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
            Root 15 (B)                  
               L--- 4(R)                   
                  L--- 3 (B)                     
                      L--- 2  (R)                                                                   
                  R--- 10 (B)                   
               R---20  (B)                    
                  L--- 17 (R)                    
                  R--- 21 (R)

          Nodes: 8
        """
        #Return 0 if the tree is empty
        if self.root == self.NIL:
            return 0
        #It is delegated to the count-nodes function of the Node class
        return self.root.count_nodes(self.NIL)
    
    def is_balanced_tree(self):
        """
        Method that checks whether the binary tree is balanced or not.

        Parameters:
            The method acts on the object itself
        
        Return:
            bool:True if the tree is balanced, False otherwise
        """
        #Check if the tree is empty
        if self.root == self.NIL:
            return True
        else:
            #The height of the possible left and right children of the tree is checked by calling the height function
            if self.root.get_left():
                left=self.root.get_left().height(self.NIL) 
            else:
                left = 0

            if self.root.get_right():
                right=self.root.get_right().height(self.NIL) 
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
            Root 15 (B)                  
               L--- 4(R)                   
                  L--- 3 (B)                     
                      L--- 2  (R)                                                                   
                  R--- 10 (B)                   
               R---20  (B)                    
                  L--- 17 (R)                    
                  R--- 21 (R)
                    
            Average depth: 2
        """
        #Check the tree is not empty
        if self.root is self.NIL:
            return 0
        #It is delegated to the average_depth_node function of the Node class
        depth= self.root.average_depth_node(0,self.NIL)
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
            Root 15 (B)                  
               L--- 4(R)                   
                  L--- 3 (B)                     
                      L--- 2  (R)                                                                   
                  R--- 10 (B)                   
               R---20  (B)                    
                  L--- 17 (R)                    
                  R--- 21 (R)
            Longest path: [2,3,4,15]
        """
        #Check is the tree is empty
        if self.root == self.NIL:
            print("Empty tree")
        #It is delegated to the longest_path_node method of the Node class
        longest_path = self.root.longest_path_node(self.NIL)
        return longest_path

def pre_order(tree: RedBlackTree) ->None:
    """
    Function to print the tree in preorder

    Parameters:
        tree (BinaryTree): Binary search tree to be printed
    
    Return:
        The tree is displayed on the screen with the established order
    
    Example:
         Root 15 (B)                  
               L--- 4(R)                   
                  L--- 3 (B)                     
                      L--- 2  (R)                                                                   
                  R--- 10 (B)                   
               R---20  (B)                    
                  L--- 17 (R)                    
                  R--- 21 (R)

           Pre-orden: 15,4,3,2,10,10,17,21     
    """
    #Check that there are nodes in the tree
    node = tree.root
    if node is not tree.NIL:
        #It is delegated to the pre-order function of the Node class
        node.pre_order(tree.NIL)

def in_order(tree: RedBlackTree) ->None:
    """
    Function to print the tree in OrdenCentral

    Parameters:
        tree (BinaryTree): Binary search tree to be printed
    
    Return:
        The tree is displayed on the screen with the established order
    
    Example:
         Root 15 (B)                  
               L--- 4(R)                   
                  L--- 3 (B)                     
                      L--- 2  (R)                                                                   
                  R--- 10 (B)                   
               R---20  (B)                    
                  L--- 17 (R)                    
                  R--- 21 (R)
           Orden central: 2,3,4,10,15,17,20,21    
    """
    #Check that there are nodes in the tree
    node = tree.root
    if node:
        #It is delegated to the in-order function of the Node class
        node.in_order(tree.NIL)


def post_order(tree: RedBlackTree) ->None:
    """
    Function to print the tree in Postorden

    Parameters:
        tree (BinaryTree): Binary search tree to be printed
    
    Return:
        The tree is displayed on the screen with the established order
    
    Example:
         Root 15 (B)                  
               L--- 4(R)                   
                  L--- 3 (B)                     
                      L--- 2  (R)                                                                   
                  R--- 10 (B)                   
               R---20  (B)                    
                  L--- 17 (R)                    
                  R--- 21 (R)

           Post-orden: 2,3,10,4,17,21,20,15  
    """

    #Check that there are nodes in the tree
    node = tree.root
    if node:
        #It is delegated to the post-order function of the Node class
        node.post_order(tree.NIL)

def level_order(tree: RedBlackTree) ->None:
    """
    Function to print the tree by levels from left to right

    Parameters:
        tree (BinaryTree): Binary search tree to be printed
    
    Return:
        The tree is displayed on the screen with the established order
    
    Example:
         Root 15 (B)                  
               L--- 4(R)                   
                  L--- 3 (B)                     
                      L--- 2  (R)                                                                   
                  R--- 10 (B)                   
               R---20  (B)                    
                  L--- 17 (R)                    
                  R--- 21 (R)
           Por Niveles: 15,4,20,3,10,17,21,2   
    """
    #Start with the root node
    node = tree.root
    if node is not tree.NIL:
        #A queue is created to insert in the nodes
        queue=Queue(10)
        queue.enqueue(node)
        while not queue.is_empty():
            #The first element inserted into the queue is printed
            node = queue.dequeue()
            print(node)
            #The left child is saved first and then the right child to ensure that they will be dequeued and printed in that order (FIFO)
            if node.get_left() is not tree.NIL:
                queue.enqueue(node.get_left())
            if node.get_right() is not tree.NIL:
                queue.enqueue(node.get_right())
    #If the tree is empty there is nothing to print
    else:
        return
    
def plot_rb_tree(tree, title="Árbol Rojo-Negro")->None:
    """
    Function using the matplotlib and networkx libraries to plot the generated trees.
    All constants can be modified to customize the design as desired.
    
    Parameters:
        tree(RedBlackTree): Tree to plot
        title(str)
    
    Returs:
        Plots the created tree
    """
    #Constants
    NODE_SIZE    = 2000
    H_SPACING    = 2.0    
    V_SPACING    = 1.5    
    FIGSIZE      = (15, 10)  
    EDGE_COLOR   = "black"
    FONT_WEIGHT  = "bold"
    

    # 1) graph construction and collection of colors/labels
    G = nx.DiGraph()
    node_colors = []
    node_labels = {}
    font_colors = {}

    def _add(node):
        if node is None or node == tree.NIL or node.key is None:
            return
        nid = str(node.key)
        G.add_node(nid)
        node_labels[nid] = nid
        color = "red" if node.is_red() else "black"
        node_colors.append(color)
        font_colors[nid] = "white" if not node.is_red() else "black"
        left, right = node.get_left(), node.get_right()
        if left and left != tree.NIL and left.key is not None:
            G.add_edge(nid, str(left.key))
            _add(left)
        if right and right != tree.NIL and right.key is not None:
            G.add_edge(nid, str(right.key))
            _add(right)

    if tree.root is None or tree.root.key is None:
        print("El árbol está vacío.")
        return
    _add(tree.root)

    # 2) Calculating positions  in‑order
    pos = {}
    def _assign_pos(node, depth=0, x_ctr=[0]):
        if node is None or node == tree.NIL or node.key is None:
            return
        _assign_pos(node.get_left(),  depth+1, x_ctr)
        x = x_ctr[0] * H_SPACING
        y = -depth * V_SPACING
        pos[str(node.key)] = (x, y)
        x_ctr[0] += 1
        _assign_pos(node.get_right(), depth+1, x_ctr)

    _assign_pos(tree.root)

    # 3) Drawing
    fig, ax = plt.subplots(figsize=FIGSIZE)
    nx.draw(
        G, pos,
        labels=node_labels,
        node_size=NODE_SIZE,
        node_color=node_colors,
        edgecolors=EDGE_COLOR,
        arrows=False,
        ax=ax
    )
    # Text over the nodes
    for nid, (x, y) in pos.items():
        ax.text(
            x, y, nid,
            ha='center', va='center',
            color=font_colors[nid],
            weight=FONT_WEIGHT
        )

    ax.set_title(title, fontsize=16, fontweight=FONT_WEIGHT)
    ax.axis('off')
    plt.tight_layout()
    plt.show()

#Test functions
def built_tree():
    #Built a RedBlack Tree
    tree = RedBlackTree()
    tree.insert(10, 10)
    tree.insert(20, 20)
    tree.insert(15,15)
    tree.insert(17,17)
    tree.insert(21,21)
    tree.insert(4,4)
    tree.insert(3,3)
    tree.insert(2,2)
    return tree

def test_insert(tree:'RedBlackTree'):
    print("Insert nodes:")
    print("After inserting 84 → expected (in-order): 2 (R), 3 (B), 4 (R), 10 (B), 15 (B), 17 (R), 20 (B), 21 (R), 84 (R)")
    tree.insert(84, 84)
    tree.show()
    plot_rb_tree(tree, title="Red-Black Tree after inserting 84")

def test_delete(tree:'RedBlackTree'):
    print("Delete nodes:")
    print("After removing 2 → expected (in-order): 3 (B), 4 (R), 10 (B), 15 (B), 17 (R), 20 (B), 21 (R)")
    tree.delete(2)
    plot_rb_tree(tree, title="Red-Black Tree after removing 2")
    print("After removing 3 → expected (in-order): 4 (R), 10 (B), 15 (B), 17 (R), 20 (B), 21 (R)")
    tree.delete(3)
    plot_rb_tree(tree, title="Red-Black Tree after removing 3")

def test_pre_order(tree:'RedBlackTree'):
    print("Preorden:")
    print("Expected: 15 (B), 4 (B), 10 (R), 20 (R), 17 (B), 21 (B), 84 (R)")
    pre_order(tree)

def test_in_order(tree:'RedBlackTree'):
    print("Orden central:")
    print("Expected: 4 (B), 10 (R), 15 (B), 17 (B), 20 (R), 21 (B), 84 (R)")
    in_order(tree)
def test_post_order(tree:'RedBlackTree'):
    print("Postorden")
    print("Expected: 10 (R), 4 (B), 17 (B), 84 (R), 21 (B), 20 (R), 15 (B)")
    post_order(tree)

def test_level_order(tree:'RedBlackTree'):
    print("Por Niveles:")
    print("Expected: 15 (B), 4 (B), 20 (R), 10 (R), 17 (B), 21 (B), 84 (R)")
    level_order(tree)

def test_num_nodes(tree:'RedBlackTree'):
    print("Current number of nodes:")
    print("Expected value: 7")
    print("Real:",tree.count_nodes_tree())
    print("Number of nodes after adding a node:")
    print("Expected value: 8")
    tree.insert(84)
    print(tree.count_nodes_tree())

def test_is_balanced(tree:'RedBlackTree'):
    tree.show() 
    print("Is the tree balanced?") 
    print("Expected: True") 
    print("Real:",tree.is_balanced_tree())
    print("Is the tree leaning?")
    print("Expected:False")
    print("Real:",tree.skew())
def test_average_depth(tree:'RedBlackTree'):
    print("Leaf node depth")
    print("Expected: 2")
    print("Real:",tree.average_depth())

def test_longest_path(tree: 'RedBlackTree'):
    print("Longest path (leaf->root)")
    tree.show()
    print("Expected:[84, 84, 20, 15]")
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


