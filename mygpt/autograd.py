import ast

# Auto gradient

class Value:
    def __init__(self,data,_children=(),_op=""):
        self.data=data
        self.grad=0.0
        self._children=set(_children)
        self._op = _op

    def add(self,other):
        other = other if isinstance(other,Value) else Value(other)
        return Value(self.data + other.data,_children=(self,other),_op="+")

    def sub(self,other):
        other = other if isinstance(other,Value) else Value(other)
        return Value(self.data - other.data,_children=(self,other),_op="-")

    def mul(self,other):
        other = other if isinstance(other,Value) else Value(other)
        return Value(self.data * other.data,_children=(self,other),_op="*")

    def div(self,other):
        other = other if isinstance(other,Value) else Value(other)
        return Value(self.data / other.data,_children=(self,other),_op="//")

    def exp(self,other):
        other = other if isinstance(other,Value) else Value(other)
        return Value(self.data ** other.data,_children=(self,other),_op="**")


OPS = { ast.Add:"+" , ast.Sub:"-" , ast.Mult:"*" , ast.Div:"/" , ast.Pow:"**" }
def parser(function_as_str): 
    tree = ast.parse(function_as_str, mode="eval").body

    def traverse(node):
        value_node = Value(0)

        if isinstance(node,ast.BinOp):
            value_node._children.add(traverse(node.left))
            value_node._op = OPS.get(type(node.op))
            value_node._children.add(traverse(node.right))
        elif isinstance(node,ast.Name):
            value_node.data = node.id
        elif isinstance(node,ast.Constant):
            value_node.data = node.value

        return value_node


    value_node = traverse(tree)
    return value_node


func = "x ** 2 + 6 ** y"
print(parser(func))
