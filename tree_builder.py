class EmployeeNode:
    '''
    A class to represent a node in the binary tree.
    Attributes:
        name (str): The name of the employee.
        left (EmployeeNode): The left child node.
        right (EmployeeNode): The right child node.
    '''
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None

class TeamTree:
    '''
    A class to represent a binary tree for managing a team structure.
    '''
    def __init__(self):
        self.root = None

    def insert(self, manager_name, employee_name, side, current_node=None):
        if self.root is None:
            print("❌ No team lead exists. Add a root first.")
            return

        if current_node is None:
            current_node = self.root

        # Found the manager
        if current_node.name == manager_name:
            if side == "left":
                if current_node.left is None:
                    current_node.left = EmployeeNode(employee_name)
                    print(f"✅ {employee_name} added to the LEFT of {manager_name}")
                else:
                    print("❌ Left side already occupied.")
            elif side == "right":
                if current_node.right is None:
                    current_node.right = EmployeeNode(employee_name)
                    print(f"✅ {employee_name} added to the RIGHT of {manager_name}")
                else:
                    print("❌ Right side already occupied.")
            else:
                print("❌ Side must be 'left' or 'right'.")
            return

        # Keep searching recursively
        if current_node.left:
            self.insert(manager_name, employee_name, side, current_node.left)

        if current_node.right:
            self.insert(manager_name, employee_name, side, current_node.right)

    def print_tree(self, node=None, level=0):
        if node is None:
            if level == 0:
                node = self.root
                if node is None:
                    print("❌ No team to display.")
                    return
            else:
                return

        print("  " * level + f"- {node.name}")
        self.print_tree(node.left, level + 1)
        self.print_tree(node.right, level + 1)


"""

The way that recursive insertion works is by starting at the top of the tree and making its way down until the correct manager is found.
The insert function begins at the root of the tree and checks if the current node's name matches the manager's name.
If it does match the new employee is added to the requested left or right side if that spot is available.
If it does not match the function keeps searching by calling itself on the left and right child nodes.
This continues until the crrect managfer is found or the entire tree has been searched.
One challenge I faced was making sure the recursion didn't keep running after an emploiyee was added.
Without clear stopping points the function would continue to search through the tree and casue confusing output.
Another challenge I faced was handling cases where something goes wrong such as trying to add an employee inder a manager that does not exsist.
Adding clear error messages helped make the code more user friendly. This also helped with making the issues easier to see and debug.
Trees are useful when data has a clear structure . In the real world these kinds of systems are used in many applications such as organizational charts, file systems, and decision trees.
Compared to lists or dictionaries trees make it easier to show the relationships between the parents and children.
This makes them a good choice when data needs to be structered and displayed in an organized way.

"""