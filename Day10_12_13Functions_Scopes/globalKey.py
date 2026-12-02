name = "Python"
count = 0
def counter():
    global count
    count =1
    count= count +1

counter()
counter()
print(count)

'here the output is 2 beacusw when we call the function for the first time we get 2 in count, but when we called the second time then the fuction will restart so again 2. If we dont want reset then just declare count with global keyword without giving value.count = 1 resets the value on every call. Remove it so each call continues from the previous value."'



attempts = 3
def wrong_pin():
    no = 10
    global attempts
    attempts = attempts - 1
    print("Attempts left:", attempts)

wrong_pin()
wrong_pin()
wrong_pin()
print(attempts)

'''Here's the same idea in proper technical terms, Deepi, the way you'd say it in an interview or to students.

Key terms

Namespace: A mapping from names to objects (values). Python keeps it like a dictionary: {"name": "python", "count": 2}. A namespace answers the question "what does this name refer to?"

Scope: The region of code where a name can be used directly. Scope is about where in the code. Namespace is about where the name is stored.

Global namespace (module namespace): Created when a module (a .py file) runs. It holds every name bound at the top level of that file: variables, functions and imports. In our example, name, count, attempts and the function name wrong_pin itself all live here.

Local namespace: Created each time a function is called, and discarded when the call returns. It holds that call's parameters and any names assigned inside the function.

Stack frame: The record Python creates for each running piece of code: the module, or one function call. A frame stores the current line and references to its local and global namespaces.

Call stack: The list of frames currently active. The top frame is the code running right now, and each frame below it is the code that called it. <module> is the frame for the file itself.

The rules, stated technically
A name is local to a function if it's bound inside that function (by assignment or as a parameter), unless it's declared global (or nonlocal, coming next lesson). Python decides this when it compiles the function, before running it. That's why reading a name and then assigning it in the same function raises UnboundLocalError.
The global statement tells the compiler that a name inside the function refers to the module's global namespace, so assigning to it rebinds the global variable instead of creating a local one.
At module level, the local namespace is the global namespace. For the <module> frame, both references point to the same dictionary, so locals() is globals() returns True.
Inside a function, the local namespace is separate, so locals() is globals() returns False.
What the debugger shows

The VS Code Variables panel displays the namespaces of the frame selected in the Call Stack (normally the top one, where execution is paused):

Locals = the selected frame's local namespace
Globals = the selected frame's global namespace (its module's namespace)

So:

Paused in the <module> frame: Locals and Globals are the same namespace, and both show name, count and attempts.
Paused in the wrong_pin frame: Locals is empty, because the function has no parameters and binds no local names (attempts is declared global). Globals shows the module's names.
Interview-style summary (practise saying this)

"Python stores names in namespaces. Each module has a global namespace, and each function call gets its own local namespace, created when the call starts and discarded when it returns. A name assigned inside a function is local unless it's declared global or nonlocal. At module level the local and global namespaces are the same object, which is why a debugger shows module variables under Locals. Inside a function frame, Locals shows only that call's parameters and local variables."

Tip: In the Call Stack, you can click the <module> frame while paused inside wrong_pin. The Variables panel will switch to show that frame's namespaces. Try it: it's a good way to show students how the Locals list depends on the selected frame.'''

