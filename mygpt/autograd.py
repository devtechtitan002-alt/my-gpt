import ast

# Auto gradient

class Value:
    def __init__(self,data,label="",_children=(),_op=""):  # for Numerical constants label is ""
        self.label=label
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
        return Value(self.data / other.data,_children=(self,other),_op="/")

    def exp(self,other):
        other = other if isinstance(other,Value) else Value(other)
        return Value(self.data ** other.data,_children=(self,other),_op="**")


OPS = { ast.Add:"+" , ast.Sub:"-" , ast.Mult:"*" , ast.Div:"/" , ast.Pow:"**" }


def parser(function_as_str,**kwargs): 
    tree = ast.parse(function_as_str, mode="eval").body
    vars_params = dict()
    value_node = traverse(tree, vars_params, kwargs)
    return value_node, vars_params


def traverse(node, vars_params, kwargs):
    if isinstance(node, ast.Name):
        if node.id not in vars_params:
            vars_params[node.id] = Value(kwargs.get(node.id,0.0), label=node.id)
        return vars_params[node.id]

    if isinstance(node, ast.Constant):
        return Value(node.value)

    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return Value(-1).mul(traverse(node.operand, vars_params, kwargs))

    if isinstance(node, ast.BinOp):
        left_val = traverse(node.left, vars_params, kwargs)
        right_val = traverse(node.right, vars_params, kwargs)

        ops = OPS.get(type(node.op))
        if ops == "+":
            return left_val.add(right_val)
        elif ops == "-":
            return left_val.sub(right_val)
        elif ops == "*":
            return left_val.mul(right_val)
        elif ops == "/":
            return left_val.div(right_val)
        elif ops == "**":
            return left_val.exp(right_val)

    raise ValueError(f"Unsupported syntax: {ast.dump(node)}")



temp = parser("x ** 2 + 3 * x")
print(temp[0].data)


print(parser("x + 5",x=3)[0].data)
print(parser("x * 4",x=3)[0].data)
print(parser("x ** 3",x=2)[0].data)
print(parser("x ** 2 + 3 * x",x=2)[0].data)
print(parser("x * y + x",x=2,y=3)[0].data)
print(parser("-(x+3)",x=2)[0].data)
print(parser("x / 2",x=8)[0].data)
