import random
from BinaryTree import BinaryTree, Node, plot_tree
from RedBlackTree import RedBlackTree, RBNode, plot_rb_tree


def load_words(letter:str,file:str)->list:
    """
    Function to load all words from the rae words document and store them in a python list.

    Parameters:
        letter: letter which words will be selected 
        file: file from which the words are extracted
    
    Returns:
        words(list): list of all the words in the file that begin with the same letter as the requested one
    """
    with open(file,'r',encoding='utf-8') as new_file:
        #Read the first word that begins with that letter and put it as the root
        words=[]
        for line in new_file:
            word = line.strip()
            if word[0].lower()==letter.lower():
                words.append(word)
    return words


def creat_Binary_Tree(words:list)->'BinaryTree':
    """
    Function to create a binary search tree with the word order set in the document 
    
    Parameters:
        words(list): list with words to be inserted as nodes in the tree
    
    Returs:
        tree(BinaryTree): binary search tree
    """

    root= Node(words[0])
    tree= BinaryTree(root)
    #for i in range(1,len(words)+1):
    for i in range(1,20):  
        tree.insert(words[i])
    return tree

def creat_random_Binary_Tree(words:list)->'BinaryTree':
    """
    Function to create a binary search tree with a random word order
    
    Parameters:
        words(list): list with words to be inserted as nodes in the tree
    
    Returs:
        tree(BinaryTree): binary search tree
    """
    root= Node(words[0])
    tree= BinaryTree(root)
    #for i in range(1,len(words)+1):
    for i in range(1,20): 
        tree.insert(words[i])
    return tree

def creat_RedBlack_Tree(words:list)->'RedBlackTree':
    """
    Function to create a RedBlack tree with the word order set in the document 
    
    Parameters:
        words(list): list with words to be inserted as nodes in the tree
    
    Returs:
        tree(RedBlackTree): red black tree
    """

    root= RBNode(words[0])
    tree= RedBlackTree(root)
    #for i in range(1,len(words)+1):
    for i in range(1,20):
        tree.insert(words[i])
    return tree

def creat_random_RedBlack_Tree(words:list)->'RedBlackTree':
    """
    Function to create a RedBlack tree with a random word order
    
    Parameters:
        words(list): list with words to be inserted as nodes in the tree
    
    Returs:
        tree(RedBlackTree): red black tree
    """

    root= RBNode(words[0])
    tree= RedBlackTree(root)
    #for i in range(1,len(words)+1):
    for i in range(1,20):
        tree.insert(words[i])
    return tree


def show_binarytree_data(tree:'BinaryTree',letter:str,insertion:str,number:int) -> None:
    """
    Function to display all the information regarding the binary tree.

    Parameters:
        tree(BinaryTree): binary search tree
        letter(str): node start letter
        insertion(str): order insertion mode
        number(int): information that the usuer whats
    
    Return:
        None       
        It print's the information on the terminal
    """

    if number == 0:
        print(f"Binary Tree {letter.upper()} ({insertion}):")
        print("\n")
        tree.show()
        plot_tree(tree, f"Binary Tree {letter}")
        print("\n")
    elif number == 1:
        print(f"Word from the node to the left of the root({letter}, BST): {tree.root}")
        print("\n")
    elif number == 2:
        print(f"Word from the node to the left of the root: {tree.root.get_left()}")
        print("\n")
    elif number == 3:
        print(f"Word from the node to the right of the root({letter}, BST): {tree.root.get_right()}")
        print("\n")
    elif number == 4:
        print(f"Number of nodes in the tree({letter}, BST): {tree.count_nodes_tree()}")
        print("\n") 
    elif number == 5:
        print(f"Is the tree balanced({letter}, BST)? {tree.is_balanced_tree()}")
        print("\n")
    elif number == 6:
        print(f"Is the tree skewed({letter}, BST)? {tree.skew()}")
        print("\n")
    elif number == 7:
        print(f"Tree depth({letter}, BST): {tree.height()}")
        print("\n")
    elif number == 8:
        print(f"Average depth of leaf nodes({letter}, BST): {tree.average_depth()}")
        print("\n")
    elif number == 9:
        print(f"Words that make up the longest route({letter}, BST): {tree.longest_path()}")
        print("\n") 

   
def show_RB_data(tree:'RedBlackTree',letter:str,insertion:str,number:int) -> None:
    """
    Function to display all the information regarding the redblack tree.

    Parameters:
        tree(RedBlackTree): redblack tree
        letter(str): node start letter
        insertion(str): order insertion mode
        number(int): information that the usuer whats
    Return:
        None       
        It print's the information on the terminal
    """
    if number == 0:
        print(f"RedBlack Tree {letter.upper()} ({insertion}):")
        print("\n")
        tree.show()
        plot_rb_tree(tree, f"RedBlack Tree {letter}")
        print("\n")
    elif number == 1:
        print(f"Root node word({letter}, RBT): {tree.root}")
        print("\n")
    elif number == 2:
        print(f"Word from the node to the left of the root({letter}, RBT): {tree.root.get_left()}")
        print("\n")
    elif number == 3:
        print(f"Word from the node to the right of the root({letter}, RBT): {tree.root.get_right()}")
        print("\n")
    elif number == 4: 
        print(f"Number of nodes in the tree({letter}, RBT): {tree.count_nodes_tree()}")
        print("\n") 
    elif number == 5:
        print(f"Is the tree balanced({letter}, RBT)? {tree.is_balanced_tree()}")
        print("\n")
    elif number == 6:
        print(f"Is the tree skewed({letter}, RBT)? {tree.skew()}")
        print("\n")
    elif number == 7:
        print(f"Tree depth({letter}, RBT): {tree.height()}")
        print("\n")
    elif number == 8:
        print(f"Average depth of leaf nodes({letter}, RBT): {tree.average_depth()}")
        print("\n")
    elif number == 9:
        print(f"Words that make up the longest route({letter}, RBT): {tree.longest_path()}")
        print("\n") 

def insert_delete(binary_tree:'BinaryTree', redblack_tree: 'RedBlackTree',number:int)->None:
    """
    Function to insert or delete new nodes in the already established trees
    """
    if number == 10:
        word = input("Word for new node:")
        print("Before trees:")
        print("\n")
        binary_tree.show()
        print("\n")
        redblack_tree.show()
        print("\n")
        print("After trees:")
        print("\n")
        binary_tree.insert(word)
        binary_tree.show()
        print("\n")
        redblack_tree.insert(word)
        redblack_tree.show()
        print("\n")
    else:
        word = input("Word to delete:")
        print("Before trees:")
        print("\n")
        binary_tree.show()
        print("\n")
        redblack_tree.show
        print("\n")
        print("After trees:")
        print("\n")
        binary_tree.delete(word)
        binary_tree.show()
        print("\n")
        redblack_tree.delete(word)
        redblack_tree.show()
        print("\n")

def menu()->int:
    """
    Function that prints the possible operations to be performed
    Returns the number with the operation that the user wants to perform
    """

    print("-----MENU-----")
    print("0.-  Show tree")
    print("1.-  Show root node")
    print("2.-  Show node to the left of the root")
    print("3.-  Show node to the right of the root")
    print("4.-  Number of nodes in the tree")
    print("5.-  See if tree is balanced")
    print("6.-  See if tree is skewed")
    print("7.-  Tree depth")
    print("8.-  Average depth of leaf nodes")
    print("9.-  Words that make up the longest route")
    print("10.- Insert new node")
    print("11.- Delete node")
    print("12.- Quit ")
    print("-"*20)
    print("\n")
    number = input("Choose your option:")
    return int(number)

def built_trees(letters:list,file:str,insertion:str)-> dict:
    """
    Function to create binary search trees and red-black trees with the three entered letters

    Parameters:
        letters(list): letters from which the trees will be created
        file(str): file with words
        insertion(str): way to insert words
    Returns:
        binary_trees(dict),redblack_trees(dict): two dictionaries with the trees of each letter for each type
    """

    binary_trees = {}
    redblack_trees = {}
    #Building the trees
    for letter in letters:
        words = load_words(letter,file)
        if insertion.upper() == "DEFAULT":
            binary_tree = creat_Binary_Tree(words)
            redblack_tree = creat_RedBlack_Tree(words)
        else:
            random.shuffle(words)
            binary_tree = creat_random_Binary_Tree(words)
            redblack_tree = creat_random_RedBlack_Tree(words)
        binary_trees[letter]=binary_tree
        redblack_trees[letter]=redblack_tree

    return binary_trees,redblack_trees
    


def project_logic()->None:
    """
    Function with all the project logic.
    It is responsible for storing all the information entered by the user and storing it in its appropriate tree.
    
    Parameters:
        None
    
    Returns:
        None
        Calls the corresponding functions to perform the necessary operations
    """

    #Read the file with the words
    file ="C:\\Users\\cecil\\OneDrive\\Escritorio\\Cecilia_Diaz_Alvaro_Raul_Feznandez_Gonzalez_Proyecto\\palabras_RAE_cleaned_noaccents (1).txt"
    #Ask for three letters that are stored in a list
    letters = (input("Write 3 letters (,):")).split(",")
    #Set the insertion mode
    insertion = input("Insert default (DEFAULT) or random (RANDOM) words?")
    print("\n")
    #Create the trees according to the given information
    binary_trees,redblack_trees = built_trees(letters,file,insertion)
    #Menu and operations the user whants to do
    number=menu()
    while number != 12:
        for letter in letters: 
            if number >= 0 and number <= 9:
                show_binarytree_data(binary_trees[letter],letter,insertion,number)
                show_RB_data(redblack_trees[letter],letter,insertion,number)
            elif number == 10 or number == 11:
                insert_delete(binary_trees[letter],redblack_trees[letter],number)
            else:
                print("Invalid number")
        number=menu()
    if number == 12:
        print("QUIT")

if __name__ == "__main__":
    
    project_logic()
